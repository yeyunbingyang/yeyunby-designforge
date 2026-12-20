"""设计资产、文件索引与本地管理记录。"""

from datetime import datetime, timezone
from uuid import NAMESPACE_URL, uuid4, uuid5

from sqlalchemy import JSON, ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base


def now():
    return datetime.now(timezone.utc).isoformat()


# 四个工作台迁移后沿用旧主键，确保历史链接、收藏和关联不变。
_WORKBENCH_IDS = {
    "instance:media-vault-workbench": "page_pattern:media-vault-workbench",
    "instance:series-archive-console": "page_pattern:series-archive-console",
    "instance:game-catalog-desk": "page_pattern:game-catalog-desk",
    "instance:folio-download-console": "page_pattern:folio-download-console",
}


def stable_id(key: str) -> str:
    key = _WORKBENCH_IDS.get(key, key)
    return str(uuid5(NAMESPACE_URL, "designforge/" + key))


class Resource(Base):
    __tablename__ = "resources"
    __table_args__ = (UniqueConstraint("kind", "slug"),)

    id: Mapped[str] = mapped_column(primary_key=True)
    kind: Mapped[str] = mapped_column(index=True)
    slug: Mapped[str]
    title: Mapped[str]
    summary: Mapped[str]
    category: Mapped[str] = mapped_column(index=True)
    status: Mapped[str] = mapped_column(index=True)
    available: Mapped[bool] = mapped_column(default=True)
    search_text: Mapped[str]
    attributes: Mapped[dict] = mapped_column(JSON)
    gaps: Mapped[list] = mapped_column(JSON)
    fingerprint: Mapped[str]
    version: Mapped[int] = mapped_column(default=1)
    favorite: Mapped[bool] = mapped_column(default=False)
    notes: Mapped[str] = mapped_column(default="")
    updated_at: Mapped[str] = mapped_column(default=now, onupdate=now)
    files: Mapped[list["ResourceFile"]] = relationship(
        cascade="all, delete-orphan", order_by="ResourceFile.path"
    )
    tags: Mapped[list["ResourceTag"]] = relationship(
        cascade="all, delete-orphan", order_by="ResourceTag.value"
    )
    sources: Mapped[list["Source"]] = relationship(cascade="all, delete-orphan")


class ResourceTag(Base):
    __tablename__ = "resource_tags"
    resource_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id", ondelete="CASCADE"), primary_key=True
    )
    value: Mapped[str] = mapped_column(primary_key=True, index=True)


class ResourceFile(Base):
    __tablename__ = "resource_files"
    id: Mapped[str] = mapped_column(primary_key=True)
    resource_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id", ondelete="CASCADE"), index=True
    )
    path: Mapped[str] = mapped_column(unique=True)
    role: Mapped[str]
    language: Mapped[str]
    sha256: Mapped[str]
    size: Mapped[int]


class Source(Base):
    __tablename__ = "resource_sources"
    resource_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id", ondelete="CASCADE"), primary_key=True
    )
    origin: Mapped[str] = mapped_column(primary_key=True)
    owner: Mapped[str | None]
    license: Mapped[str | None]
    collected_at: Mapped[str | None]
    verified_at: Mapped[str | None]


class Link(Base):
    __tablename__ = "resource_links"
    source_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id", ondelete="CASCADE"), primary_key=True
    )
    target_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id", ondelete="CASCADE"), primary_key=True, index=True
    )
    relation: Mapped[str] = mapped_column(primary_key=True)


class Change(Base):
    __tablename__ = "resource_changes"
    id: Mapped[int] = mapped_column(primary_key=True)
    resource_id: Mapped[str] = mapped_column(ForeignKey("resources.id"), index=True)
    action: Mapped[str]
    details: Mapped[dict] = mapped_column(JSON)
    created_at: Mapped[str] = mapped_column(default=now)


class Job(Base):
    __tablename__ = "index_jobs"
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))
    status: Mapped[str]
    started_at: Mapped[str] = mapped_column(default=now)
    ended_at: Mapped[str | None]
    logs: Mapped[list] = mapped_column(JSON)
    counts: Mapped[dict] = mapped_column(JSON, default=dict)


Index(
    "one_running_index", Job.status, unique=True, sqlite_where=Job.status == "running"
)
