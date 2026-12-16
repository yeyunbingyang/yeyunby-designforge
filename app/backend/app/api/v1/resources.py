"""目录读写、受限文件访问和异步索引入口。"""

from typing import Literal
from urllib.parse import quote
from uuid import UUID

from fastapi import APIRouter, BackgroundTasks, Depends, Query, Request, Response

from app.core.config import settings
from app.database.models.resources import Job, Resource
from app.database.repositories import catalog as repo
from app.database.session import SessionLocal
from app.modules.resources import service
from app.modules.resources.catalog import normalized
from app.schemas.resources import Detail, JobInfo, Patch, Results, Revision

router = APIRouter(tags=["资源管理"])


def local_write(request: Request):
    origin = request.headers.get("origin")
    if (
        origin
        and origin != str(request.base_url).rstrip("/")
        and origin not in settings.cors_origins
    ):
        raise service.Problem(403, "来源未授权")


def session():
    with SessionLocal() as db:
        yield db


@router.get("/resources", response_model=Results)
def resources(
    q: str = Query("", max_length=120),
    kind: str | None = None,
    category: str | None = None,
    status: str | None = None,
    tag: str | None = None,
    favorite: bool | None = None,
    available: bool = True,
    page: int = Query(1, ge=1, le=100000),
    limit: int = Query(24, ge=1, le=100),
    sort: Literal["title", "updated"] = "title",
    db=Depends(session),
):
    return repo.search(
        db,
        normalized(q).split(),
        kind,
        category,
        status,
        tag,
        favorite,
        available,
        page,
        limit,
        sort,
    )


@router.get("/resources/{uid}", response_model=Detail)
def resource(uid: UUID, db=Depends(session)):
    return repo.detail(db, service.required(db, Resource, str(uid)))


@router.get("/resources/{uid}/package")
def package(uid: UUID, db=Depends(session)):
    slug, data = service.design_package(db, str(uid))
    return Response(data, media_type="application/zip", headers={
        "Content-Disposition": "attachment; filename*=UTF-8''" + quote(slug + ".zip"),
        "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff",
    })


@router.patch(
    "/resources/{uid}", response_model=Detail, dependencies=[Depends(local_write)]
)
def edit_resource(uid: UUID, patch: Patch, db=Depends(session)):
    return service.change(db, str(uid), patch)


@router.get("/resources/{uid}/changes", response_model=list[Revision])
def history(uid: UUID, db=Depends(session)):
    service.required(db, Resource, str(uid))
    return repo.changes(db, str(uid))


@router.get("/catalog/counts", response_model=dict[str, int])
def counts(db=Depends(session)):
    return repo.counts(db)


@router.get("/files/{uid}")
def file(
    uid: UUID, download: bool = False, thumbnail: bool = False, db=Depends(session)
):
    name, data = service.read_file(db, str(uid))
    attachment = download or name.lower().endswith((".png", ".webp", ".jpg"))
    headers = {
        "Content-Security-Policy": "default-src 'none'; sandbox",
        "X-Content-Type-Options": "nosniff",
        "Cache-Control": "no-store",
    }
    if (
        thumbnail
        and not download
        and name.endswith(".webp")
        and data[:4] == b"RIFF"
        and data[8:12] == b"WEBP"
    ):
        return Response(data, media_type="image/webp", headers=headers)
    if attachment:
        headers["Content-Disposition"] = "attachment; filename*=UTF-8''" + quote(name)
    return Response(
        data,
        media_type="application/octet-stream" if attachment else "text/plain",
        headers=headers,
    )


@router.post(
    "/catalog/reindex",
    status_code=202,
    response_model=JobInfo,
    dependencies=[Depends(local_write)],
)
def rescan(background_tasks: BackgroundTasks, db=Depends(session)):
    job = service.reserve(db)
    background_tasks.add_task(service.background, job.id)
    return job


@router.get("/jobs/{uid}", response_model=JobInfo)
def task(uid: UUID, db=Depends(session)):
    return service.required(db, Job, str(uid))
