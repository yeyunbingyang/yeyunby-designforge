import {
  useState,
  useEffect,
  useRef,
  useCallback,
  lazy,
  Suspense,
} from "react";
import {
  Routes,
  Route,
  Link,
  NavLink,
  Navigate,
  useLocation,
  useNavigate,
} from "react-router-dom";
import {
  LayoutDashboard,
  PanelsTopLeft,
  Bookmark,
  History,
  MousePointer2,
  Layers,
  Box,
  Search,
  Database,
  RefreshCw,
  Menu,
  X,
  ChevronRight,
  PanelLeft,
  SwatchBook,
  Clapperboard,
  FileStack,
} from "lucide-react";
import { Entry, catalog, favorite, reindex, isPages, historyKey } from "../services/api";
import { Library, Empty, brand } from "../components/library";
import { Dashboard, Browse } from "../features/Browse";
const Detail = lazy(() => import("../features/Detail"));
const links = [
  ["", "工作台", LayoutDashboard],
  ["favorites", "我的收藏", Bookmark],
  ["recent", "最近浏览", History],
  ["design-systems", "设计系统", Layers, "design_system"],
  ["pages", "页面模板", PanelsTopLeft, "page_pattern"],
  ["interactions", "交互案例", MousePointer2, "interaction"],
  ["instances", "演示实例", Box, "instance"],
  ["components", "组件库", SwatchBook, "component"],
  ["motions", "动效库", Clapperboard, "motion"],
  ["all", "全部资源", FileStack],
] as const;
const navGroups: Record<string, string> = {
  "": "工作空间",
  "design-systems": "风格设计",
  pages: "资源库",
  all: "目录",
};
function LegacyStyles() {
  const { search, hash } = useLocation();
  const params = new URLSearchParams(search);
  params.set("mode", "style");
  return <Navigate replace to={{ pathname: "/design-systems", search: params.toString(), hash }} />;
}
const refreshLabel = isPages ? "刷新在线资源" : "重新扫描资源目录";
function historyIds(): string[] {
  try {
    const ids = JSON.parse(localStorage.getItem(historyKey) || "[]");
    return Array.isArray(ids) ? ids : [];
  } catch {
    return [];
  }
}
export default function App() {
  const [items, set] = useState<Entry[]>([]),
    [recent, remember] = useState(historyIds),
    [error, fail] = useState(""),
    [ready, loaded] = useState(false),
    [busy, sync] = useState(false);
  const [toast, notify] = useState(""),
    [open, toggle] = useState(false),
    [rail, collapse] = useState(false);
  const input = useRef<HTMLInputElement>(null);
  const { pathname, search, state } = useLocation(),
    navigate = useNavigate();
  const [, section, id] = pathname.split("/");
  const current = items.find((i) => i.id === id);
  const active = links.find((l) => l[0] === section);
  const reload = useCallback(async () => {
    fail("");
    try {
      set(await catalog());
      loaded(true);
    } catch {
      fail(isPages ? "无法读取在线目录，请检查网络后重试。" : "无法连接资源库，请检查后端服务。");
    }
  }, []);
  useEffect(() => {
    void reload();
    function shortcut(e: KeyboardEvent) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        input.current?.focus();
        input.current?.select();
      }
      if (e.key === "Escape") toggle(false);
    }
    window.addEventListener("keydown", shortcut);
    return () => window.removeEventListener("keydown", shortcut);
  }, [reload]);
  useEffect(() => {
    if (toast) {
      const t = setTimeout(() => notify(""), 2800);
      return () => clearTimeout(t);
    }
  }, [toast]);
  useEffect(() => {
    toggle(false);
    window.scrollTo(0, 0);
    document.title =
      (current ? brand(current) : active?.[1] || "资源搜索") + " · DesignForge";
  }, [pathname, current, active]);
  const visit = useCallback(
    (id: string) =>
      remember((old) => {
        const next = [id, ...old.filter((i) => i !== id)].slice(0, 40);
        try {
          localStorage.setItem(historyKey, JSON.stringify(next));
        } catch {}
        return next;
      }),
    [],
  );
  async function mark(row: Entry) {
    try {
      const updated = await favorite(row);
      set((all) => all.map((r) => (r.id === row.id ? updated : r)));
      notify(updated.favorite ? "已添加到我的收藏" : "已取消收藏");
    } catch {
      notify(isPages ? "无法保存收藏，请允许浏览器本地存储" : "无法保存收藏，请检查连接或写入权限");
    }
  }
  async function refresh() {
    sync(true);
    try {
      const n = await reindex();
      await reload();
      notify("已同步 " + n + " 项资源");
    } catch (e) {
      notify(String(e));
    } finally {
      sync(false);
    }
  }
  return (
    <Library.Provider value={{ items, recent, mark, visit, notify }}>
      <div className={"shell " + (open ? "open " : "") + (rail ? "rail" : "")}>
        {open && (
          <button
            className="veil"
            aria-label="关闭菜单"
            onClick={() => toggle(false)}
          />
        )}
        <aside>
          <Link to="/" className="logo">
            <svg width="32" height="32" viewBox="0 0 32 32" fill="currentColor">
              <path d="M2 9 16 1l14 8-14 8zM2 14l14 8 14-8v5l-14 8-14-8z" />
              <path opacity=".53" d="M2 22l14 8 14-8v3l-14 7-14-7z" />
            </svg>
            <span>DesignForge</span>
          </Link>
          <nav>
            {links.map(([path, label, Icon, kind]) => {
              const count = kind
                ? items.filter((i) => i.kind === kind).length
                : undefined;
              return (
                <div key={path}>
                  {navGroups[path] && <small>{navGroups[path]}</small>}
                  <NavLink to={"/" + path} title={label} end={!path}>
                    <Icon />
                    <span>{label}</span>
                    {count !== undefined && <em>{count}</em>}
                  </NavLink>
                </div>
              );
            })}
          </nav>
          <div className="db">
            <Database />
            <span>
              {isPages ? "在线资源库" : "本地资源库"}
              <small>
                <i className={ready && !error ? "online" : ""} />
                {busy
                  ? "索引中"
                  : error
                    ? "连接中断"
                    : ready
                      ? "已连接"
                      : "连接中"}
              </small>
            </span>
            <button
              className="icon"
              title={refreshLabel}
              aria-label={refreshLabel}
              disabled={busy}
              onClick={refresh}
            >
              <RefreshCw className={busy ? "spin" : ""} />
            </button>
          </div>
        </aside>
        <div className="workspace">
          <header>
            <button
              className="icon desktop"
              aria-label="切换侧栏"
              onClick={() => collapse(!rail)}
            >
              <PanelLeft />
            </button>
            <button
              className="icon mobile"
              aria-label="菜单"
              onClick={() => toggle(!open)}
            >
              {open ? <X /> : <Menu />}
            </button>
            <div className="crumb">
              <Link to="/">工作空间</Link>
              <ChevronRight />
              <Link to={section === "design-systems" && id ? { pathname: "/design-systems", search: state?.catalogSearch } : active ? "/" + active[0] : "/all"}>
                {active?.[1] ||
                  (section === "search" ? "搜索结果" : "全部资源")}
              </Link>
              {current && (
                <>
                  <ChevronRight />
                  <strong>{brand(current)}</strong>
                </>
              )}
            </div>
            <form
              className="search"
              onSubmit={(e) => {
                e.preventDefault();
                navigate(
                  "/search?q=" +
                    encodeURIComponent(input.current!.value.trim()),
                );
              }}
            >
              <Search />
              <input
                key={search + section}
                type="search"
                maxLength={120}
                ref={input}
                aria-label="全局搜索"
                placeholder="搜索风格、品牌、资源…"
                defaultValue={new URLSearchParams(search).get("q") || ""}
              />
              <kbd>Ctrl K</kbd>
            </form>
            <Link
              to="/favorites"
              className="icon"
              title="我的收藏"
              aria-label="我的收藏"
            >
              <Bookmark />
            </Link>
          </header>
          <main>
            {error ? (
              <div className="empty">
                {error}
                <button className="btn" onClick={reload}>
                  重试
                </button>
              </div>
            ) : !ready ? (
              <Empty text="正在读取资源库…" />
            ) : (
              <Suspense fallback={<Empty text="正在打开资源…" />}>
                <Routes>
                  <Route path="/" element={<Dashboard />} />
                  <Route path="/styles" element={<LegacyStyles />} />
                  {links.slice(1).map(([path, label, , kind]) => (
                    <Route
                      key={path}
                      path={"/" + path}
                      element={
                        <Browse
                          key={path}
                          title={label}
                          section={path}
                          kind={kind}
                        />
                      }
                    />
                  ))}
                  <Route
                    path="/search"
                    element={<Browse title="搜索结果" section="search" />}
                  />
                  {["/design-systems/:id/:tab?", "/asset/:id"].map((path) => (
                    <Route
                      key={path}
                      path={path}
                      element={<Detail key={id} item={current} />}
                    />
                  ))}
                  <Route
                    path="*"
                    element={
                      <Empty text="该模块暂未开放，请从左侧选择已收录的资源。" />
                    }
                  />
                </Routes>
              </Suspense>
            )}
          </main>
        </div>
        {toast && (
          <div className="toast" role="status">
            {toast}
          </div>
        )}
      </div>
    </Library.Provider>
  );
}
