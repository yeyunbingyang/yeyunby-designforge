"""同步时只刷新文件派生字段，保留本地管理信息。"""

from collections import Counter

from sqlalchemy import delete, func, select, update
from sqlalchemy.orm import Session, selectinload

from app.database.models.resources import (
    Change,
    Job,
    Link,
    Resource,
    ResourceFile,
    ResourceTag,
    Source,
    now,
    stable_id,
)
from app.schemas.resources import Detail, Related, Results, Summary


def sync(db: Session, records: dict):
    counts = Counter(
        resources=len(records),
        files=sum(len(r["files"]) for r in records.values()),
        created=0,
        changed=0,
        unchanged=0,
        missing=0,
    )
    existing = {r.id: r for r in db.scalars(select(Resource))}
    db.execute(delete(Link))
    edges = []
    history = []
    for key, row in records.items():
        uid = stable_id(key)
        item = existing.pop(uid, None)
        for edge in row["links"]:
            edges.append(
                Link(
                    source_id=uid,
                    target_id=stable_id(edge["target"]),
                    relation=edge["relation"],
                )
            )
        if item is None:
            item = Resource(id=uid, status=row["status"], version=1)
            db.add(item)
            action = "created"
        elif item.available and item.fingerprint == row["fingerprint"]:
            counts["unchanged"] += 1
            continue
        else:
            if item.status == "published" and item.fingerprint != row["fingerprint"]:
                raise ValueError("已发布资源发生变化，请先用独立草稿审核")
            item.version += 1
            action = "changed"
            for model in (ResourceFile, ResourceTag, Source):
                db.execute(delete(model).where(model.resource_id == uid))
            if item.status == "review":
                item.status = "draft"
        counts[action] += 1
        for field, value in row["values"].items():
            setattr(item, field, value)
        item.available = True
        item.fingerprint = row["fingerprint"]
        history.append(
            Change(
                resource_id=uid,
                action=action,
                details={"version": item.version, "sha256": item.fingerprint},
            )
        )
        item.files = [ResourceFile(**data) for data in row["files"]]
        item.sources = [Source(**data) for data in row["sources"]]
        item.tags = [ResourceTag(value=t) for t in row["tags"]]
    for item in existing.values():
        if item.available:
            counts["missing"] += 1
            item.available = False
            db.add(
                Change(
                    resource_id=item.id,
                    action="missing",
                    details={"version": item.version},
                )
            )
    db.flush()
    db.add_all(history + edges)
    return dict(counts)


def summary(row):
    fields = {
        k: getattr(row, k)
        for k in Summary.model_fields
        if k not in {"tags", "cover_id"}
    }
    fields["cover_id"] = next(
        (f.id for f in row.files if f.role == "cover" and f.path.endswith(".webp")),
        None,
    )
    return Summary(**fields, tags=[t.value for t in row.tags])


def search(
    db, words, kind, category, status, tag, favorite, available, page, limit, sort
):
    query = select(Resource).where(Resource.available == available)
    for column, val in (
        (Resource.kind, kind),
        (Resource.category, category),
        (Resource.status, status),
        (Resource.favorite, favorite),
    ):
        if val is not None:
            query = query.where(column == val)
    if tag:
        query = query.where(Resource.tags.any(ResourceTag.value == tag))
    for word in words:
        query = query.where(Resource.search_text.contains(word, autoescape=True))
    total = db.scalar(select(func.count()).select_from(query.subquery()))
    order = Resource.updated_at.desc() if sort == "updated" else Resource.title
    rows = db.scalars(
        query.options(selectinload(Resource.tags), selectinload(Resource.files))
        .order_by(order, Resource.id)
        .offset((page - 1) * limit)
        .limit(limit)
    )
    return Results(
        total=total, page=page, limit=limit, items=[summary(row) for row in rows]
    )


def detail(db, item):
    related = []
    for origin, target, direction in (
        (Link.source_id, Link.target_id, "out"),
        (Link.target_id, Link.source_id, "in"),
    ):
        query = (
            select(Resource, Link.relation)
            .join(Link, target == Resource.id)
            .where(origin == item.id)
        )
        for other, relation in db.execute(query):
            related.append(
                Related(
                    id=other.id,
                    title=other.title,
                    kind=other.kind,
                    relation=relation,
                    direction=direction,
                )
            )
    return Detail(
        **summary(item).model_dump(),
        attributes=item.attributes,
        notes=item.notes,
        files=item.files,
        sources=item.sources,
        related=related,
    )


def edit(db, item, changes):
    for field, value in changes.items():
        setattr(item, field, value)
    db.add(
        Change(
            resource_id=item.id,
            action="edit",
            details={
                k: v if k != "notes" else "备注已更新" for k, v in changes.items()
            },
        )
    )
    db.commit()
    return detail(db, item)


def changes(db, uid):
    return db.scalars(
        select(Change)
        .where(Change.resource_id == uid)
        .order_by(Change.id.desc())
        .limit(100)
    ).all()


def interrupt_jobs(db):
    db.execute(
        update(Job)
        .where(Job.status == "running")
        .values(status="failed", ended_at=now(), logs=["服务中断，需重新扫描"])
    )
    db.commit()


def counts(db):
    return dict(
        db.execute(
            select(Resource.kind, func.count())
            .where(Resource.available)
            .group_by(Resource.kind)
        ).all()
    )
