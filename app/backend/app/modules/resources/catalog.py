"""将兼容目录和新资产清单解析为可重复导入的快照。"""

import hashlib
import json
import os
import re
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.database.models.resources import stable_id
from app.database.session import BACKEND_ROOT

PROJECT = Path(os.environ.get("DESIGNFORGE_ROOT", BACKEND_ROOT.parents[1])).resolve()
TYPES = {
    "visual-styles": "design_style",
    "page-patterns": "page_pattern",
    "component-patterns": "component",
    "interactions": "interaction",
    "motion": "motion",
    "instances": "instance",
}
EXTENSIONS = {
    ".md",
    ".html",
    ".yaml",
    ".css",
    ".js",
    ".json",
    ".webp",
    ".png",
    ".jpg",
    ".svg",
}
SLUG = re.compile(r"[\w-]+(?:\.[\w-]+)*")
PACKAGE = {
    "index.html": ("preview", "zh"),
    "DESIGN.md": ("specification", "en"),
    "DESIGN.zh.md": ("translation", "zh"),
    "cover.webp": ("cover", "und"),
    "metadata.yaml": ("metadata", "zh"),
}


def normalized(value):
    return unicodedata.normalize("NFKC", value).casefold()


def inside(root, path):
    root = root.absolute()
    target = path.resolve()
    if (
        not target.is_relative_to(root)
        or target != path.absolute()
        or ".." in path.parts
    ):
        raise ValueError("路径超出范围或使用链接")
    return target


def load(folder, path):
    file = inside(folder, path)
    text = file.read_text("utf-8-sig")
    return json.loads(text) if file.suffix == ".json" else yaml.safe_load(text)


class Item(BaseModel):
    model_config = ConfigDict(extra="forbid")
    path: str
    role: str
    language: str = "und"


class Origin(BaseModel):
    origin: str = Field(min_length=1)
    owner: str | None = None
    license: str | None = None
    collected_at: str | None = None
    verified_at: str | None = None

    @field_validator("origin")
    @classmethod
    def clean_origin(cls, value):
        url = urlsplit(value)
        if url.query or url.fragment or url.username or url.password:
            raise ValueError("来源不能包含会话信息")
        if url.scheme:
            if url.scheme not in {"http", "https"} or not url.hostname:
                raise ValueError("非法来源")
        elif (
            not value.startswith(("docs/", "content/"))
            or ".." in value
            or "\\" in value
        ):
            raise ValueError("非法本地来源")
        return value


class Relation(BaseModel):
    target: str
    relation: str


class Manifest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1)
    category: str = Field(min_length=1)
    summary: str = ""
    tags: list[str] = []
    status: str = Field(default="draft", pattern="^(draft|review|inbox|researching)$")
    files: list[Item] = Field(min_length=1)
    relations: list[Relation] = []
    source: Origin | None = None


class Profile(BaseModel):
    brand: str = Field(min_length=1)
    styleName: str = Field(min_length=1)
    summary: str
    aliases: list[str]
    tags: list[str]
    overview: str


def inventory(project=PROJECT):
    project = project.resolve()
    root = inside(project, project / "content")
    records = {}
    paths = set()

    def add(kind, slug, manifest, directory, attributes=None, gaps=None, *, derived=False):
        key = kind + ":" + slug
        if key in records or not SLUG.fullmatch(slug):
            raise ValueError("资产标识无效或重复")
        files = []
        # 纯五文件包的风格索引与设计系统共用一份元数据，不重复登记文件路径。
        for entry in ([] if derived else manifest.files):
            if Path(entry.path).anchor or ":" in entry.path:
                raise ValueError("文件清单只接受相对路径")
            target = inside(root, inside(directory, directory / entry.path))
            if target in paths or target.suffix.lower() not in EXTENSIONS:
                raise ValueError("文件重复或不支持此类型")
            paths.add(target)
            raw = target.read_bytes()
            path = target.relative_to(root).as_posix()
            files.append(
                dict(
                    id=stable_id("file:" + path),
                    path=path,
                    role=entry.role,
                    language=entry.language,
                    size=len(raw),
                    sha256=hashlib.sha256(raw).hexdigest(),
                )
            )
        extra = attributes or {}
        tags = sorted(set(manifest.tags))
        keywords = [
            slug,
            manifest.title,
            manifest.summary,
            manifest.category,
            *tags,
            extra.get("brand", ""),
            extra.get("overview", ""),
            extra.get("nameEn", ""),
            *extra.get("suitableFor", []),
            *extra.get("aliases", []),
        ]
        missing = list(gaps or [])
        if not manifest.source:
            missing.append("缺少来源")
        if not manifest.source or not manifest.source.license:
            missing.append("许可待核验")
        if not manifest.source or not manifest.source.verified_at:
            missing.append("未记录核验时间")
        values = dict(
            kind=kind,
            slug=slug,
            title=manifest.title,
            summary=manifest.summary,
            category=manifest.category,
            search_text=normalized(" ".join(keywords)),
            attributes=extra,
            gaps=missing,
        )
        payload = dict(
            values=values,
            files=files,
            tags=tags,
            status=manifest.status,
            sources=[manifest.source.model_dump()] if manifest.source else [],
            links=[r.model_dump() for r in manifest.relations],
        )
        digest = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()
        ).hexdigest()
        records[key] = dict(**payload, fingerprint=digest)

    # 目录为准，旧索引未列出的缺稿品牌也必须保留。
    archive = project / "docs/sources/research/getdesign-home/index.json"
    evidence = load(project / "docs/sources", archive) if archive.exists() else {}
    origins = {entry["slug"]: entry for entry in evidence.get("entries", [])}
    systems = inside(root, root / "design-systems")
    for folder in sorted(systems.iterdir()):
        if not folder.is_dir():
            continue
        inside(systems, folder)
        slug = folder.name
        origin = origins.get(slug)
        source = (
            Origin(
                origin=origin["detail"],
                owner="GetDesign",
                collected_at=evidence.get("startedAt"),
            )
            if origin
            else None
        )
        extra = {}
        gaps, files = [], []
        style_path = folder / "style.yaml"
        metadata = folder / "metadata.yaml"
        flat = metadata.is_file()
        if flat:
            meta = load(folder, metadata)
            if (meta.get("schemaVersion"), meta.get("type"), meta.get("id")) != (
                3, "design-system", slug
            ):
                raise ValueError(f"{slug} 元数据与设计系统目录不一致")
            if meta.get("files") != {
                "html": "index.html", "specification": "DESIGN.md",
                "translation": "DESIGN.zh.md", "cover": "cover.webp",
            }:
                raise ValueError(f"{slug} 的五文件映射不正确")
            style = meta["style"]
            profile = Profile.model_validate({
                **style, "brand": meta["brand"], "styleName": style["name"],
                "overview": style.get("overview", style["nameEn"]),
            })
            origin_data = meta.get("source") or {}
            if origin_data.get("url"):
                source = Origin(
                    origin=origin_data["url"], owner=origin_data.get("organization"),
                    license=None if origin_data.get("license") == "unknown" else origin_data.get("license"),
                    collected_at=origin_data.get("collectedAt"), verified_at=origin_data.get("verifiedAt"),
                )
            for name, (role, language) in PACKAGE.items():
                if inside(folder, folder / name).is_file():
                    files.append(Item(path=name, role=role, language=language))
                else:
                    gaps.append(f"缺少 {name}")
        elif style_path.exists():
            profile = Profile.model_validate(load(folder, style_path))
        if flat or style_path.exists():
            extra = profile.model_dump()
            if flat:
                extra.update(schemaVersion=3, nameEn=style["nameEn"],
                             suitableFor=style.get("suitableFor", []),
                             workflow=meta.get("workflow", {}), sync=meta.get("sync", {}),
                             version=meta.get("version", {}))
            add(
                "design_style",
                slug,
                Manifest(
                    title=profile.styleName,
                    summary=profile.summary,
                    category="视觉风格",
                    tags=profile.tags,
                    source=source,
                    files=[Item(path="style.yaml" if style_path.exists() else "metadata.yaml",
                                role="style", language="zh")],
                    relations=[
                        Relation(target="design_system:" + slug, relation="describes")
                    ],
                ),
                folder,
                extra.copy(),
                derived=flat and not style_path.exists(),
            )
        else:
            gaps.append("待归纳风格")
        if not flat and (folder / "workflow.yaml").is_file():
            progress = load(folder, folder / "workflow.yaml")
            if progress["asset"] != slug:
                raise ValueError("工作记录与目录不一致")
            extra["workflow"] = {
                key: progress.get(key)
                for key in ("status", "steps", "issues", "nextAction")
            }
            files.append(Item(path="workflow.yaml", role="workflow", language="zh"))
        elif flat and (folder / "workflow.yaml").is_file():
            files.append(Item(path="workflow.yaml", role="legacy-workflow", language="zh"))
        for sub in ("specification", "localized", "previews", "assets"):
            base = inside(folder, folder / sub)
            for path in sorted(base.rglob("*")):
                if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
                    continue
                rel = path.relative_to(folder).as_posix()
                role, language = {
                    "specification/DESIGN.md": ("specification", "en"),
                    "localized/DESIGN.zh.md": ("translation", "zh"),
                    "localized/DESIGN.zh-en.md": ("bilingual", "zh-en"),
                    "localized/preview.html": ("preview", "zh"),
                    "localized/preview-dark.html": ("preview-dark", "zh"),
                    "localized/directory-hero.webp": ("cover", "und"),
                }.get(
                    rel, ("preview" if path.suffix == ".html" else "attachment", "und")
                )
                if flat and sub != "assets" and role != "bilingual":
                    role = "legacy-" + role
                files.append(Item(path=rel, role=role, language=language))
        if not files:
            # 忽略空目录，独立风格使用自己的清单。
            if not extra:
                continue
            raise ValueError(f"{slug} 只有风格资料，请改用 visual-styles 下的独立清单")
        if not any(f.role == "specification" for f in files):
            gaps.append("缺少英文 DESIGN.md")
        title = extra.get("brand") or (origin or {}).get("title", slug).removesuffix(
            " DESIGN.md"
        )
        if extra:
            title = extra["styleName"] + " · " + title
        add(
            "design_system",
            slug,
            Manifest(
                title=title,
                category="设计系统",
                summary=extra.get("summary", ""),
                source=source,
                files=files,
                tags=extra.get("tags", []),
            ),
            folder,
            extra,
            gaps,
        )

    for filename, kind in (
        ("page-patterns.json", "page_pattern"),
        ("workbench-instances.json", "instance"),
    ):
        catalog = root / "catalog" / filename
        if not catalog.exists():
            continue
        for page in load(root, catalog)["items"]:
            rel = Path(page["previewPath"]).relative_to(
                "content/page-patterns/real-projects"
            )
            assets = [Item(path=rel.as_posix(), role="preview", language="zh")]
            if page.get("coverPath"):
                cover = Path(page["coverPath"]).relative_to("content/page-patterns/real-projects")
                assets.append(Item(path=cover.as_posix(), role="cover", language="und"))
            add(
                kind,
                page["slug"],
                Manifest(
                    title=page["title"],
                    category=page["category"],
                    tags=page["features"],
                    files=assets,
                ),
                root / "page-patterns/real-projects",
            )

    for directory, kind in TYPES.items():
        base = inside(root, root / directory)
        for path in sorted(base.rglob("asset.yaml")):
            folder = inside(base, path.parent)
            manifest = Manifest.model_validate(load(folder, path))
            manifest.files.append(
                Item(path="asset.yaml", role="metadata", language="zh")
            )
            add(kind, folder.name, manifest, folder)
    for row in records.values():
        for link in row["links"]:
            if link["target"] not in records:
                raise ValueError("关联目标不存在")
    return records
