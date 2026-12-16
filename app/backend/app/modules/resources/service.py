"""索引任务与资源访问规则。"""

import hashlib
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from sqlalchemy.exc import IntegrityError

from app.database.models.resources import Job, Resource, ResourceFile, now
from app.database.repositories import catalog as repo
from app.database.session import SessionLocal
from app.modules.resources.catalog import EXTENSIONS, PACKAGE, PROJECT, inside, inventory


class Problem(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def reserve(db):
    job = Job(status="running", logs=["开始检查资产目录和来源"])
    db.add(job)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise Problem(409, "已有扫描任务正在执行") from exc
    return job


def run(job_id, project=PROJECT, session_factory=SessionLocal):
    with session_factory() as db:
        try:
            records = inventory(project)
            if not records:
                raise ValueError("空目录")
            job = db.get(Job, job_id)
            if not job or job.status != "running":
                return
            job.counts = repo.sync(db, records)
            job.status = "completed"
            job.logs = [*job.logs, "路径与关联已检查，索引事务提交"]
            job.ended_at = now()
            db.commit()
        except Exception as exc:
            db.rollback()
            job = db.get(Job, job_id)
            if job and job.status == "running":
                job.status = "failed"
                job.logs = [
                    *job.logs,
                    f"{type(exc).__name__}：扫描失败，已保留旧索引。请检查清单和文件。",
                ]
                job.ended_at = now()
                db.commit()
            raise


def background(job_id):
    try:
        run(job_id)
    except Exception:
        # 失败原因已按类型保存在任务表，不将路径、SQL 或资源正文输出到日志。
        return


def required(db, model, uid):
    row = db.get(model, uid)
    if row is None:
        raise Problem(404, "记录不存在")
    return row


def change(db, uid, patch):
    row = required(db, Resource, uid)
    data = patch.model_dump(exclude_none=True)
    if not data:
        raise Problem(422, "请指定要修改的字段")
    if "status" in data and data["status"] != row.status:
        allowed = {
            "inbox": {"draft", "archived"},
            "researching": {"draft", "archived"},
            "draft": {"review", "archived"},
            "review": {"draft", "archived", "rejected"},
            "archived": {"draft"},
            "rejected": {"draft"},
        }
        if data["status"] not in allowed.get(row.status, set()):
            raise Problem(409, "当前状态不允许该变更")
        if data["status"] == "review" and not row.available:
            raise Problem(409, "缺失资源不能送审")
    return repo.edit(db, row, data)


def read_file(db, uid, project=PROJECT):
    record = required(db, ResourceFile, uid)
    if not required(db, Resource, record.resource_id).available:
        raise Problem(410, "资源已不在目录中")
    try:
        root = inside(project, project / "content")
        path = inside(root, root / record.path)
        if path.suffix.lower() not in EXTENSIONS:
            raise ValueError("格式不支持")
        data = path.read_bytes()
    except (OSError, ValueError) as exc:
        raise Problem(404, "资源文件不可用") from exc
    if hashlib.sha256(data).hexdigest() != record.sha256:
        raise Problem(409, "文件已变更，请重新扫描")
    return path.name, data


def design_package(db, uid):
    """只打包当前系统已登记的五文件和依赖，沿用原件的路径与摘要检查。"""
    system = required(db, Resource, uid)
    if system.kind != "design_system" or system.attributes.get("schemaVersion") != 3:
        raise Problem(404, "当前资源没有独立包")
    prefix = f"design-systems/{system.slug}/"
    files = {f.path.removeprefix(prefix): f for f in system.files if f.path.startswith(prefix)}
    if not PACKAGE.keys() <= files.keys():
        raise Problem(409, "交付文件不完整")
    data = BytesIO()
    with ZipFile(data, "w", ZIP_DEFLATED) as package:
        for name, file in files.items():
            if name in PACKAGE or name.startswith("assets/"):
                _, raw = read_file(db, file.id)
                package.writestr(f"{system.slug}/{name}", raw)
    return system.slug, data.getvalue()


if __name__ == "__main__":
    with SessionLocal() as session:
        uid = reserve(session).id
        print("任务", uid)
    run(uid)
    with SessionLocal() as session:
        print(session.get(Job, uid).counts)
