"""资源目录 API 的输入输出。"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class DTO(BaseModel):
    model_config = ConfigDict(from_attributes=True, extra="forbid")


class Summary(DTO):
    id: str
    kind: str
    slug: str
    title: str
    summary: str
    category: str
    status: str
    tags: list[str]
    version: int
    favorite: bool
    available: bool
    updated_at: str
    gaps: list[str]
    cover_id: str | None = None


class FileInfo(DTO):
    id: str
    resource_id: str
    path: str
    language: str
    role: str
    size: int
    sha256: str


class SourceInfo(DTO):
    origin: str
    owner: str | None
    license: str | None
    collected_at: str | None
    verified_at: str | None


class Related(DTO):
    id: str
    kind: str
    title: str
    relation: str
    direction: str


class Detail(Summary):
    notes: str
    attributes: dict
    files: list[FileInfo]
    sources: list[SourceInfo]
    related: list[Related]


class Results(DTO):
    total: int
    page: int
    limit: int
    items: list[Summary]


class Patch(DTO):
    favorite: bool | None = None
    notes: str | None = Field(default=None, max_length=2000)
    status: Literal["draft", "review", "archived", "rejected"] | None = None


class JobInfo(DTO):
    id: str
    status: str
    started_at: str
    ended_at: str | None
    counts: dict
    logs: list[str]


class Revision(DTO):
    action: str
    details: dict
    created_at: str
