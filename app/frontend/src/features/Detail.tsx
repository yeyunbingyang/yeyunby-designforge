import { useState, useEffect, useMemo, useRef } from "react";
import { Link, NavLink, useParams, useLocation } from "react-router-dom";
import {
  ArrowRight,
  RotateCcw,
  Maximize2,
  Minimize2,
  Download,
  Smartphone,
  Monitor,
  ArrowLeft,
  ExternalLink,
} from "lucide-react";
import Markdown from "react-markdown";
import gfm from "remark-gfm";
import { parse } from "yaml";
import {
  Entry,
  Detail,
  AssetFile,
  detail,
  read,
  fileUrl,
  packageUrl,
} from "../services/api";
import {
  useLibrary,
  Save,
  Empty,
  brand,
  CopyText,
  route,
} from "../components/library";
import { Parameters, Tokens, glossary } from "./Parameters";

// 旧工作台使用浏览器存储和地址栏。仅在隔离副本中提供临时状态，重置后清空。
function workbenchPreview(file: AssetFile, html: string) {
  if (!file.path.startsWith("page-patterns/real-projects/")) return html;
  const localState = `<script>
    (() => {
      const values = new Map();
      Object.defineProperty(window, "localStorage", { value: {
        getItem: key => values.get(String(key)) ?? null,
        setItem: (key, value) => values.set(String(key), String(value)),
        removeItem: key => values.delete(String(key)),
        clear: () => values.clear(),
        key: index => Array.from(values.keys())[index] ?? null,
        get length() { return values.size; }
      }});
      window.previewRoute = { hash: "" };
      const update = (_, title, url) => {
        window.previewRoute.hash = new URL(url, "https://preview.invalid/").hash;
      };
      history.replaceState = update;
      history.pushState = update;
    })();
  </script>`;
  return localState + html
    .replaceAll("location.hash", "previewRoute.hash")
    .replaceAll("new URL(rawUrl, location.origin)", 'new URL(rawUrl, "https://preview.invalid/")');
}

function Preview({ file, system }: { file: AssetFile; system?: Detail }) {
  const frame = useRef<HTMLIFrameElement>(null);
  const { tab = "home" } = useParams();
  const [examples, showExamples] = useState(false);
  const { search, state } = useLocation();
  const standalone = !!system && new URLSearchParams(search).has("standalone");
  useEffect(() => {
    if (!system) return;
    function receive(event: MessageEvent) {
      if (event.source !== frame.current?.contentWindow || event.data?.type !== "designforge:page") return;
      showExamples(event.data.index === 3);
    }
    window.addEventListener("message", receive);
    return () => window.removeEventListener("message", receive);
  }, [system]);
  const [code, set] = useState(""),
    [bad, fail] = useState(false),
    [full, max] = useState(false),
    [small, phone] = useState(false),
    [key, reset] = useState(0);
  useEffect(() => {
    let ok = true;
    set("");
    fail(false);
    read(file)
      .then((s) => {
        if (ok) set(workbenchPreview(file, s));
      })
      .catch(() => {
        if (ok) fail(true);
      });
    return () => {
      ok = false;
    };
  }, [file.id, file.sha256, key]);
  useEffect(() => {
    function esc(e: KeyboardEvent) {
      if (e.key === "Escape") max(false);
    }
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, []);
  // 仅允许独立文档内的样式、脚本与内嵌媒体，禁用同源权限、表单、弹窗和宿主访问。
  const policy = `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; media-src data: blob:; font-src data:; form-action 'none'; base-uri 'none'">`;
  return (
    <section className={["viewer", full && "full", system && "packageViewer", standalone && "standalone"].filter(Boolean).join(" ")}>
      <div className="between">
        {system ? (
          <div className="tools">
            <Link className="icon" aria-label="返回设计系统列表" to={{ pathname: "/design-systems", search: state?.catalogSearch }}><ArrowLeft /></Link>
            <strong>{brand(system)}</strong>
            <span className="packageStatus">v{system.attributes.version?.asset} · {system.attributes.sync?.status === "synced" ? "已同步" : "待复核"}</span>
            <Save item={system} />
          </div>
        ) : <strong>隔离预览</strong>}
        <div className="tools">
          {system && <>
            <details className="packageMenu">
              <summary className="btn"><Download />下载</summary>
              <div>
                <a download={system.slug + ".html"} href={fileUrl(file.id, "?download=true")}>独立 HTML</a>
                {system.files.filter(f => f.role === "specification").map(f =>
                  <a key={f.id} download="DESIGN.md" href={fileUrl(f.id, "?download=true")}>英文 DESIGN.md</a>
                )}
                <a download={system.slug + ".zip"} href={packageUrl(system.id)}>完整资源包 ZIP</a>
              </div>
            </details>
            <Link className="icon" aria-label="独立窗口打开" target="_blank" rel="noopener" to={route(system) + "?standalone=1"}><ExternalLink /></Link>
          </>}
          <button
            className="icon"
            aria-label="手机宽度"
            aria-pressed={small}
            onClick={() => phone(!small)}
          >
            {small ? <Monitor /> : <Smartphone />}
          </button>
          <button
            className="icon"
            aria-label="重置预览"
            onClick={() => reset(key + 1)}
          >
            <RotateCcw />
          </button>
          <button
            className="icon"
            aria-label={full ? "退出全屏" : "全屏预览"}
            onClick={() => max(!full)}
          >
            {full ? <Minimize2 /> : <Maximize2 />}
          </button>
        </div>
      </div>
      {system && examples && !standalone && system.related.some(r => r.kind !== "design_style") &&
        <Related data={system} />}
      {bad ? (
        <Empty text="样张读取失败，请检查文件版本" />
      ) : code ? (
        <iframe
          ref={frame}
          key={key}
          onLoad={() => {
            if (system && tab !== "home" && ["params","md","examples"].includes(tab)) {
              frame.current?.contentWindow?.postMessage({type: "designforge:open", tab}, "*");
            }
          }}
          title="交互样张"
          sandbox="allow-scripts"
          referrerPolicy="no-referrer"
          style={{ width: small ? 390 : "100%" }}
          srcDoc={"<!doctype html>" + policy + code}
        />
      ) : (
        <Empty text="读取样张…" />
      )}
    </section>
  );
}
function Related({ data }: { data: Detail }) {
  return (
    <div className="relations">
      {data.related
        .filter((r) => r.kind !== "design_style")
        .map((r) => (
          <Link className="btn" key={r.id} to={route(r)}>
            {r.title}
            <ArrowRight />
          </Link>
        ))}
    </div>
  );
}
function Md({ text, base }: { text: string; base?: string }) {
  return (
    <div className="md">
      <Markdown
        skipHtml
        remarkPlugins={[gfm]}
        components={{
          code: ({ children }) => {
            const group = String(children).match(
              /^\{(colors|typography|spacing|rounded|components)\./,
            )?.[1];
            const index = group
              ? [
                  "",
                  "colors",
                  "typography",
                  "",
                  "spacing",
                  "rounded",
                  "",
                  "components",
                ].indexOf(group)
              : -1;
            return base && index > 0 ? (
              <Link className="token" to={base + "/params#p" + index}>
                <code>{children}</code>
              </Link>
            ) : (
              <code>{children}</code>
            );
          },
          img: ({ alt }) => <span>{alt}</span>,
          a: ({ children }) => <span>{children}</span>,
        }}
      >
        {text}
      </Markdown>
    </div>
  );
}
function sections(raw: string) {
  const blocks = raw.trim().split(/(?=^##\s+\S)/m);
  return blocks
    .map((body) => ({ name: body.match(/^##\s+(.+)/)?.[1], body }))
    .filter((b) => b.body);
}
function documentData(raw: string) {
  const match = raw.match(
    /^\uFEFF?---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/,
  );
  const body = match ? raw.slice(match[0].length) : raw;
  let tokens: Tokens = {},
    warning = "";
  if (match)
    try {
      tokens = parse(match[1], { maxAliasCount: 10 }) || {};
    } catch {
      warning = "原文前置字段解析失败，已保留原始文本。";
    }
  else
    warning = raw
      ? "原文没有结构化前置字段。"
      : "缺少英文 DESIGN.md，复制已停用。";
  return { tokens, warning, body, front: match?.[1] };
}
function Reader({
  doc,
  zh,
}: {
  doc: ReturnType<typeof documentData>;
  zh: string;
}) {
  const [mode, set] = useState(doc.body ? "英文" : "中文");
  const en = sections(doc.body),
    cn = sections(zh).filter((b) => b.name !== "设计词元原值");
  const english = en.filter((b) => b.name),
    chinese = cn.filter((b) => b.name);
  const pairs = english.length === chinese.length;
  const main = mode === "中文" ? cn : en;
  const groups = main.map((b, i) => ({
    ...b,
    id: "chapter" + i,
    other: b.name
      ? pairs
        ? chinese[english.indexOf(b)]
        : chinese.find((c) => c.name === b.name)
      : undefined,
  }));
  const [current, select] = useState("");
  useEffect(() => {
    const observer = new IntersectionObserver(
      (es) => {
        const entry = es.find((e) => e.isIntersecting);
        if (entry) select(entry.target.id);
      },
      { rootMargin: "-12% 0px -62%" },
    );
    document.querySelectorAll(".chapter").forEach((n) => observer.observe(n));
    return () => observer.disconnect();
  }, [mode]);
  return (
    <>
      <div className="between readerTools">
        <div className="switch">
          {["英文", "中英对照", "中文"].map((m) => (
            <button
              key={m}
              disabled={(!zh && m !== "英文") || (!doc.body && m !== "中文")}
              aria-pressed={m === mode}
              onClick={() => set(m)}
            >
              {m}
            </button>
          ))}
        </div>
        <Link to="../params" relative="path" className="more">
          查看参数 <ArrowRight />
        </Link>
      </div>
      {mode !== "英文" && (
        <p>
          中文为本地初译，部分段落保留英文。
          {mode === "中英对照" &&
            (pairs
              ? "按章节顺序配对，数值以英文为准。"
              : "章节数有差异，仅配对同名章节。")}
        </p>
      )}
      {glossary}
      <div className="reading">
        <nav className="toc">
          {groups
            .filter((g) => g.name)
            .map((g) => (
              <a
                key={g.id}
                className={current === g.id ? "active" : ""}
                href={"#" + g.id}
              >
                {g.name}
              </a>
            ))}
          {doc.front && <a href="#front">原始参数 YAML</a>}
        </nav>
        <div className="paper">
          {groups.map((g) => (
            <section
              className={
                "chapter " + (mode === "中英对照" && g.name ? "pair" : "")
              }
              id={g.id}
              key={g.id}
            >
              <Md text={g.body} base={location.pathname.replace(/\/md$/, "")} />
              {mode === "中英对照" && g.name && (
                <Md text={g.other?.body || "对应译文待核对"} />
              )}
            </section>
          ))}
          {doc.front && (
            <details id="front" open>
              <summary>原始参数 YAML</summary>
              <pre>{doc.front}</pre>
            </details>
          )}
        </div>
      </div>
    </>
  );
}
export default function Resource({ item }: { item?: Entry }) {
  const { tab = "home" } = useParams(),
    { hash } = useLocation(),
    { visit } = useLibrary();
  const [data, put] = useState<Detail>(),
    [texts, set] = useState<Record<string, string>>({}),
    [err, fail] = useState("");
  const id = item?.id,
    version = item?.updated_at;
  useEffect(() => {
    if (!id) return;
    let live = true;
    async function load(key: string) {
      const d = await detail(key);
      const files = d.files.filter(
        (f) =>
          (d.attributes.schemaVersion !== 3 && ["specification", "translation"].includes(f.role)) ||
          f.path.endsWith("/case.md"),
      );
      const entries = await Promise.all(
        files.map(async (f) => [f.role, await read(f)]),
      );
      if (live) {
        set(Object.fromEntries(entries));
        put(d);
        visit(key);
      }
    }
    load(id).catch((e) => {
      if (live) fail(String(e));
    });
    return () => {
      live = false;
    };
  }, [id, version, visit]);
  useEffect(() => {
    if (data && hash) document.getElementById(hash.slice(1))?.scrollIntoView();
  }, [data, hash, tab]);
  const en = texts.specification || "",
    doc = useMemo(() => documentData(en), [en]);
  const [dark, toggle] = useState(false);
  if (!item) return <Empty text="未找到该资源" />;
  if (err || !data) return <Empty text={err || "加载资料…"} />;
  if (data.kind === "design_system" && data.attributes.schemaVersion === 3) {
    const main = data.files.find(f => f.role === "preview" && f.path.endsWith("/index.html"));
    return main ? <Preview key={main.id + tab} file={main} system={data} /> : <Empty text="缺少独立 index.html，请核对交付文件" />;
  }
  const preview =
    data.files.find((f) => f.role === (dark ? "preview-dark" : "preview")) ||
    data.files.find((f) => f.role === "preview");
  const specimen = preview ? <Preview key={preview.id} file={preview} /> : null;
  if (data.kind !== "design_system")
    return (
      <>
        <div className="between">
          <h1>{data.title}</h1>
          <Save item={item} />
        </div>
        <p>{data.summary}</p>
        <Related data={data} />
        {Object.values(texts).map((t, i) => (
          <Md key={i} text={t} />
        ))}
        {specimen}
      </>
    );
  const base = route(item);
  const color = String(doc.tokens.colors?.primary || "");
  const ink = String(doc.tokens.colors?.ink || "");
  const bg = String(doc.tokens.colors?.canvas || "");
  const theme = [ink, bg].every((v) => /^#[0-9a-f]{6}$/i.test(v))
    ? { "--paper": bg, "--ink": ink }
    : {};
  const accent = /^#[0-9a-f]{6}$/i.test(color) ? color : "var(--accent)";
  return (
    <div
      className="detail"
      style={{ "--brand": accent, ...theme } as React.CSSProperties & Record<"--brand", string>}
    >
      <div className="between detailHead">
        <h1>{brand(item)}</h1>
        <div className="tools">
          <Save item={item} />
          <CopyText label="复制 DESIGN.md" value={en} primary />
        </div>
      </div>
      <nav className="tabs">
        {[
          ["", "首页"],
          ["/params", "HTML 参数化说明"],
          ["/md", "HTML 化 MD"],
          ["/examples", "相关实例"],
        ].map(([path, label]) => (
          <NavLink end key={path} to={base + path}>
            {label}
          </NavLink>
        ))}
      </nav>
      {doc.warning && <p className="notice">{doc.warning}</p>}
      {tab === "home" ? (
        <>
          <div className="intro">
            <small>风格归纳 · 待复核</small>
            <h2>{data.attributes.styleName || "待归纳"}</h2>
            <p>{data.summary}</p>
            <div className="tags">
              {data.tags.map((tag) => (
                <Link key={tag} to={"/search?q=" + encodeURIComponent(tag)}>
                  {tag}
                </Link>
              ))}
            </div>
            <div className="tools">
              <Link className="btn" to={base + "/params"}>
                探索参数 <ArrowRight />
              </Link>
              {data.files.some((f) => f.role === "preview-dark") && (
                <button className="btn" onClick={() => toggle(!dark)}>
                  {dark ? "默认样张" : "深色样张"}
                </button>
              )}
            </div>
          </div>
          {specimen}
          <div className="meta">
            来源 ·{" "}
            {data.sources.map((s) => s.owner || s.origin).join("、") ||
              "待核验"}
            　{data.gaps.join(" · ")}
            {data.files
              .filter((f) => f.role === "specification")
              .map((f) => (
                <a key={f.id} href={fileUrl(f.id, "?download=true")}>
                  <Download />
                  下载英文原件
                </a>
              ))}
          </div>
        </>
      ) : tab === "params" ? (
        <Parameters doc={doc} base={base} />
      ) : tab === "md" ? (
        <Reader doc={doc} zh={texts.translation || ""} />
      ) : (
        <>
          <h2>相关实例</h2>
          <Related data={data} />
          {!data.related.some((r) => r.kind !== "design_style") && (
            <p>暂无独立关联案例，以下是本地组件样张。</p>
          )}
          {specimen || <Empty text="暂无可预览实例" />}
        </>
      )}
    </div>
  );
}
