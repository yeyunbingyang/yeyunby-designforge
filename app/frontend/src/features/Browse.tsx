import { useState, useEffect } from "react";
import { Link, useLocation, useSearchParams } from "react-router-dom";
import {
  ArrowRight,
  ArrowUpRight,
  Layers,
  Compass,
  Bookmark,
  Files,
  LayoutGrid,
  List,
  Search,
  ChevronRight,
  ChevronLeft,
  History,
} from "lucide-react";
import { Entry, catalog } from "../services/api";
import {
  useLibrary,
  Save,
  savedEntries,
  Cover,
  Empty,
  brand,
  route,
} from "../components/library";
import { Poster } from "../components/Poster";
const picks = ["linear.app", "airbnb", "dell-1996"];
const systemPicks = [
  "figma",
  "stripe",
  "apple",
  "spotify",
  "notion",
  "vercel",
  "claude",
  "github",
  "tesla",
];
function order(entries: Entry[], slugs: string[]) {
  return slugs.flatMap((slug) => entries.filter((i) => i.slug === slug));
}
export function Card({
  item,
  expanded = false,
}: {
  item: Entry;
  expanded?: boolean;
}) {
  const { items } = useLibrary();
  const { pathname, search } = useLocation();
  const style = item.kind === "design_style";
  const sys = style
    ? items.find((r) => r.kind === "design_system" && r.slug === item.slug)
    : item;
  const profile = expanded && !style
    ? items.find((r) => r.kind === "design_style" && r.slug === item.slug)
    : item;
  const title = style ? item.title : brand(item);
  const demoTitle = item.kind === "instance" ? item.title.split(" · ") : [];
  const name = item.kind === "design_system" && item.title.includes(" · ") ? item.title.split(" · ")[0] : title;
  return (
    <article className="card">
      <Link to={route(sys || item)} state={pathname === "/design-systems" ? { catalogSearch: search } : undefined}>
        {sys?.cover_id ? (
          <Cover item={sys} />
        ) : style && picks.includes(item.slug) ? (
          <Poster item={item} />
        ) : (
          <div className="fallback">
            <Files />
            {item.kind === "instance" ? "演示实例" : item.category}
          </div>
        )}
        <div className="info">
          <h3>{expanded ? profile?.title || name : demoTitle.length > 1 ? demoTitle.slice(1).join(" · ") : name}</h3>
          {style || expanded ? (
            <small>
              {sys ? brand(sys) : item.category}　·　
              {(profile || item).tags.slice(0, 2).join(" / ")}
            </small>
          ) : (
            <small>
              {demoTitle.length > 1 ? demoTitle[0] : item.title.includes(" · ")
                ? title
                : item.category}
            </small>
          )}
          {expanded && <p>{profile?.summary || item.summary}</p>}
        </div>
      </Link>
      <Save item={sys || item} />
    </article>
  );
}
function Block({
  title,
  to,
  rows,
}: {
  title: string;
  to: string;
  rows: Entry[];
}) {
  if (!rows.length) return null;
  return (
    <section className="block">
      <div className="between">
        <h2>{title}</h2>
        <Link className="more" to={to}>
          查看全部 <ArrowRight />
        </Link>
      </div>
      <div className="grid">
        {rows.map((item) => (
          <Card key={item.id} item={item} />
        ))}
      </div>
    </section>
  );
}
export function Dashboard() {
  const { items, recent } = useLibrary();
  const systems = items.filter((i) => i.kind === "design_system"),
    styles = items.filter((i) => i.kind === "design_style"),
    saved = new Set(items.filter((i) => i.favorite).map((i) =>
      i.kind === "design_style" || i.kind === "design_system" ? "system:" + i.slug : i.id
    ));
  const seen = recent.flatMap((id) => items.filter((i) => i.id === id));
  const metrics = [
    ["全部资源", items.length, "all", Files],
    ["设计系统", systems.length, "design-systems", Layers],
    ["最近浏览", seen.length, "recent", History],
    ["我的收藏", saved.size, "favorites", Bookmark],
  ] as const;
  const show = order(systems, systemPicks);
  return (
    <>
      <div className="between">
        <h1>工作台</h1>
        <Link className="btn" to="/design-systems?mode=style">
          <Compass />
          浏览风格
        </Link>
      </div>
      <div className="metrics">
        {metrics.map(([label, n, path, Icon]) => (
          <Link key={path} to={"/" + path}>
            <span>
              <Icon />
            </span>
            <div>
              <small>{label}</small>
              <b>{n}</b>
            </div>
            <ArrowUpRight />
          </Link>
        ))}
      </div>
      {!items.length && <Empty text="资源库为空，请从侧栏重新扫描" />}
      <Block title="精选风格" to="/design-systems?mode=style" rows={order(styles, picks)} />
      <Block
        title="设计系统"
        to="/design-systems"
        rows={show.length ? show.slice(0, 8) : systems.slice(0, 8)}
      />
      <Block title="最近浏览" to="/recent" rows={seen.slice(0, 4)} />
    </>
  );
}
export function Browse({
  title,
  section,
  kind,
}: {
  title: string;
  section: string;
  kind?: string;
}) {
  const { items, recent } = useLibrary();
  const [params, update] = useSearchParams();
  const q = params.get("q") || "",
    tag = params.get("tag") || "",
    list = params.get("view") === "list",
    page = Number(params.get("page")) || 1;
  const [value, setValue] = useState(q),
    [hits, setHits] = useState<string[] | null>(null),
    [error, fail] = useState(false);
  const patch = (key: string, v: string) => {
    const next = new URLSearchParams(params);
    if (key !== "page") next.delete("page");
    if (v) next.set(key, v);
    else next.delete(key);
    update(next, { replace: key === "q" });
    window.scrollTo(0, 0);
  };
  useEffect(() => {
    setValue(q);
    fail(false);
    setHits(null);
    if (!q) return;
    let alive = true;
    const t = setTimeout(
      () =>
        catalog(q)
          .then((rows) => {
            if (alive) setHits(rows.map((i) => i.id));
          })
          .catch(() => {
            if (alive) fail(true);
          }),
      180,
    );
    return () => {
      alive = false;
      clearTimeout(t);
    };
  }, [q, items]);
  const systems = kind === "design_system";
  if (kind === "page_pattern" && !items.some((item) => item.kind === kind)) {
    return (
      <>
        <h1>{title} <sup>0</sup></h1>
        <div className="empty" role="status">
          <strong>暂未收录独立页面模板</strong>
          <p>这里收录可单独复用的页面，例如登录页、搜索结果页或详情页。</p>
          <Link className="btn" to="/instances">查看完整系统演示</Link>
        </div>
      </>
    );
  }
  const styles = systems && params.get("mode") === "style";
  const profiles = new Map(items.filter((r) => r.kind === "design_style").map((r) => [r.slug, r]));
  const paired = new Set(items.filter((r) => r.kind === "design_system").map((r) => r.slug));
  const combine = systems || section === "search" || section === "favorites";
  const clear = () => update(styles ? { mode: "style" } : {});
  let rows = items.filter((i) => {
    const orphan = i.kind === "design_style" && !paired.has(i.slug);
    if (kind && i.kind !== kind && !(systems && orphan)) return false;
    if (combine && i.kind === "design_style" && !orphan) return false;
    const profile = combine && i.kind === "design_system" ? profiles.get(i.slug) : undefined;
    if (q && !hits?.includes(i.id) && !(profile && hits?.includes(profile.id))) return false;
    if (tag && !i.tags.includes(tag) && !profile?.tags.includes(tag)) return false;
    if (section === "favorites" || params.has("saved")) return savedEntries(i, items).length > 0;
    return true;
  });
  if (section === "recent")
    rows = recent.flatMap((id) => rows.filter((i) => i.id === id));
  else if (params.has("az"))
    rows.sort((a, b) => brand(a).localeCompare(brand(b), "zh"));
  else if (styles || systems) {
    const first = order(rows, picks);
    rows = [...first, ...rows.filter((i) => !first.includes(i))];
  }
  const count = styles ? 12 : 16,
    pages = Math.ceil(rows.length / count),
    p = Math.max(1, Math.min(page, pages));
  return (
    <>
      <div className={systems ? "between catalogTitle" : "between"}>
        <h1>
          {title} <sup>{rows.length}</sup>
        </h1>
        {systems && (
          <div className="switch catalogModes" role="group" aria-label="设计系统视图">
            <button aria-pressed={styles} onClick={() => !styles && patch("mode", "style")}>
              <Compass size={16} />风格视图
            </button>
            <button aria-pressed={!styles} onClick={() => styles && patch("mode", "")}>
              <Layers size={16} />资源视图
            </button>
          </div>
        )}
        <div className="switch" role="group" aria-label="排列方式">
          {[LayoutGrid, List].map((Icon, i) => (
            <button
              key={i}
              className="icon"
              aria-label={i ? "列表" : "网格"}
              aria-pressed={list === !!i}
              onClick={() => patch("view", i ? "list" : "")}
            >
              <Icon />
            </button>
          ))}
        </div>
      </div>
      <div className="filters">
        <label className="search">
          <Search />
          <input
            type="search"
            aria-label="筛选资源"
            maxLength={120}
            placeholder="输入风格名、品牌或关键词"
            value={value}
            onChange={(e) => {
              setValue(e.target.value);
              patch("q", e.target.value);
            }}
          />
        </label>
        {section !== "favorites" && (
          <button
            className="btn"
            aria-pressed={params.has("saved")}
            onClick={() => patch("saved", params.has("saved") ? "" : "1")}
          >
            <Bookmark />
            仅收藏
          </button>
        )}
        {section !== "recent" && (
          <select
            aria-label="排序"
            value={params.get("az") || ""}
            onChange={(e) => patch("az", e.target.value)}
          >
            <option value="">默认排序</option>
            <option value="1">名称排序</option>
          </select>
        )}
      </div>
      {(styles || systems) && (
        <div className="tags">
          {[
            "",
            "明亮",
            "深色",
            "暖色",
            "极简",
            "摄影",
            "插画",
            "渐变",
            "开发者",
            "金融",
            "复古",
          ].map((t) => (
            <button
              key={t}
              aria-pressed={tag === t}
              onClick={() => patch("tag", t)}
            >
              {t || "全部"}
            </button>
          ))}
        </div>
      )}
      {error ? (
        <Empty text="查询失败，请清除条件重试" reset={clear} />
      ) : q && !hits ? (
        <Empty text="正在搜索…" />
      ) : !rows.length ? (
        <Empty
          text={
            params.size
              ? "没有符合条件的资源"
              : section === "favorites"
                ? "点击卡片上的书签即可收藏"
                : section === "recent"
                  ? "打开资源后会在这里留下记录"
                  : "尚未收录资源"
          }
          reset={q || tag || params.has("saved") ? clear : undefined}
        />
      ) : (
        <div className={list ? "rows" : "grid"}>
          {rows.slice((p - 1) * count, p * count).map((item) => (
            <Card key={item.id} item={item} expanded={styles} />
          ))}
        </div>
      )}
      {pages > 1 && (
        <div className="pager">
          <button
            aria-label="上一页"
            className="btn"
            disabled={p === 1}
            onClick={() => patch("page", String(p - 1))}
          >
            <ChevronLeft />
          </button>
          {p} / {pages}
          <button
            aria-label="下一页"
            className="btn"
            disabled={p === pages}
            onClick={() => patch("page", String(p + 1))}
          >
            <ChevronRight />
          </button>
        </div>
      )}
    </>
  );
}
