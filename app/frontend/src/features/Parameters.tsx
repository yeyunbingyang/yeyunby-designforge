import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { CopyText } from "../components/library";
export type Tokens = Record<string, Record<string, string>>;
type Group = Record<string, string>;
const terms = [
  ["画布 Canvas", "页面最底层的背景。"],
  ["设计词元 Token", "给颜色、间距等参数起的可复用名称。"],
  ["字距 Tracking", "相邻文字间额外留出的空间。"],
  ["悬停 Hover", "指针停在控件上时显示的反馈。"],
  ["缓动 Easing", "让移动从慢到快或由快变慢的速度曲线。"],
  ["透视 Perspective", "模拟近大远小，距离越小，前后差异越明显。"],
  ["层级 Elevation", "用阴影或表面明暗提示谁离你更近。"],
];
export const glossary = (
  <details className="gloss">
    <summary>术语白话解读</summary>
    {terms.map(([k, v]) => (
      <p key={k}>
        <b>{k}</b>　{v}
      </p>
    ))}
  </details>
);
const topics = [
  "设计理念",
  "配色",
  "字体",
  "布局",
  "间距",
  "圆角",
  "阴影",
  "组件",
  "动效",
  "3D 特效",
];
const pattern = [
  /overview|theme|atmosphere/i,
  /color/i,
  /typography|typeface/i,
  /layout|responsive/i,
  /spacing|layout/i,
  /shape|rounded|component/i,
  /elevation|shadow|depth/i,
  /component/i,
  /motion|animation/i,
  /3d|perspective/i,
];
const pairs = (v: unknown): [string, string][] =>
  Object.entries(v && typeof v === "object" ? v : {}).map(([k, x]) => [
    k,
    String(x),
  ]);
function Demo({ index }: { index: number }) {
  const [value, set] = useState([0, 0, 0, 8, 0, 0, 15, 0, 1200, 28][index]),
    [play, toggle] = useState(
      !window.matchMedia("(prefers-reduced-motion: reduce)").matches,
    );
  const label =
    index === 3
      ? "列数"
      : index === 6
        ? "模糊半径 px"
        : index === 8
          ? "单程时长 ms"
          : "旋转角度 °";
  return (
    <div className="demo">
      <small>教学示例 · 自由调节，非规范原值</small>
      <div className="stage">
        {index === 3 ? (
          <div
            style={{
              display: "grid",
              gap: 6,
              gridTemplateColumns: "repeat(" + value + ",1fr)",
              width: "100%",
            }}
          >
            {Array.from({ length: value }, (_, n) => (
              <i key={n} />
            ))}
          </div>
        ) : index === 6 ? (
          <div
            className="shadow"
            style={{ boxShadow: "0 8px " + value + "px #12244d88" }}
          >
            Aa
          </div>
        ) : index === 8 ? (
          <div className="track">
            <i
              style={{
                animationDuration: value + "ms",
                animationPlayState: play ? "running" : "paused",
              }}
            />
          </div>
        ) : (
          <div
            className="cube"
            style={{ transform: "rotateX(-22deg) rotateY(" + value + "deg)" }}
          >
            {[
              "",
              "Y(90deg)",
              "Y(180deg)",
              "Y(270deg)",
              "X(90deg)",
              "X(-90deg)",
            ].map((r, i) => (
              <i
                key={i}
                style={{
                  transform: (r ? "rotate" + r : "") + " translateZ(35px)",
                }}
              >
                {i + 1}
              </i>
            ))}
          </div>
        )}
      </div>
      <label>
        {label} · {value}
        <input
          type="range"
          min={index === 8 ? 400 : 1}
          max={index === 3 ? 12 : index === 6 ? 60 : index === 8 ? 3000 : 360}
          value={value}
          onChange={(e) => set(+e.target.value)}
        />
      </label>
      {index === 8 && (
        <button className="btn" onClick={() => toggle(!play)}>
          {play ? "暂停" : "播放"}
        </button>
      )}
    </div>
  );
}
function ComponentSample({
  entries,
  tokens,
}: {
  entries: [string, Group][];
  tokens: Tokens;
}) {
  const [pressed, set] = useState(""),
    [size, resize] = useState(1);
  function resolve(v: string) {
    const m = /^\{([\w-]+)\.([\w-]+)\}$/.exec(v);
    return m ? tokens[m[1]]?.[m[2]] : v;
  }
  return (
    <>
      <div className="switch">
        {["小", "原始尺寸", "大"].map((s, i) => (
          <button key={s} aria-pressed={size === i} onClick={() => resize(i)}>
            {s}
          </button>
        ))}
      </div>
      <p>点击查看选中反馈，变体按原文分别列出。未定义的样式沿用平台默认值。</p>
      {entries.map(([k, v]) => (
        <div className="sample" key={k}>
          <button
            aria-pressed={pressed === k}
            disabled={/disabled/.test(k)}
            onClick={() => set(pressed === k ? "" : k)}
            style={{
              backgroundColor: resolve(v.backgroundColor),
              color: resolve(v.textColor),
              borderRadius: resolve(v.rounded),
              padding: v.padding || "8px 14px",
              scale: String([0.85, 1, 1.1][size]),
            }}
          >
            {pressed === k ? "已选择" : k}
          </button>
          <code>
            {pairs(v)
              .map(([a, b]) => a + " " + b)
              .join(" · ")}
          </code>
        </div>
      ))}
    </>
  );
}
export function Parameters({
  doc,
  base,
}: {
  doc: { tokens: Tokens; body: string };
  base: string;
}) {
  const { tokens, body } = doc;
  const [active, set] = useState(0);
  useEffect(() => {
    const watcher = new IntersectionObserver(
      (entries) => {
        for (const en of entries)
          if (en.isIntersecting) set(Number(en.target.id.slice(1)));
      },
      { rootMargin: "-15% 0px -60%" },
    );
    document.querySelectorAll(".topic").forEach((el) => watcher.observe(el));
    return () => watcher.disconnect();
  }, []);
  const groups = body.trim().split(/(?=^##\s+\S)/m);
  const fonts = Object.entries(tokens.typography || {}) as unknown as [
    string,
    Group,
  ][];
  const components = Object.entries(tokens.components || {}) as unknown as [
    string,
    Group,
  ][];
  const structured = pairs(tokens.colors);
  const found = Array.from(new Set(body.match(/#[0-9a-f]{6}\b/gi) || []));
  const colors = structured.length
    ? structured
    : found.map((color, i): [string, string] => ["正文色值 " + (i + 1), color]);
  const shadows = Array.from(
    body.matchAll(/box-shadow:\s*([^`;\n]+)/gi),
    (m) => m[1],
  ).filter((v) => CSS.supports("box-shadow", v));
  const values = topics.map(
    (_, i) =>
      [
        true,
        colors.length,
        fonts.length,
        true,
        pairs(tokens.spacing).length,
        pairs(tokens.rounded).length,
        true,
        components.length,
        true,
        true,
      ][i],
  );
  return (
    <>
      {glossary}
      <div className="reading">
        <nav className="toc">
          {topics.map((name, i) => (
            <a
              key={name}
              className={active === i ? "active" : ""}
              href={"#p" + i}
            >
              {name}
            </a>
          ))}
        </nav>
        <div>
          {topics.map((name, i) => {
            const chapter = groups.findIndex((g) =>
              pattern[i].test(g.split("\n")[0]),
            );
            const passage = groups[chapter]
              ?.split("\n")
              .slice(1)
              .join(" ")
              .trim()
              .split(/\s+(?=### )/)[0];
            const vals = pairs(tokens[i === 4 ? "spacing" : "rounded"]);
            return (
              <section className="topic" key={i} id={"p" + i}>
                <div className="between">
                  <h2>{name}</h2>
                  <Link
                    className="more"
                    to={
                      base +
                      "/md" +
                      (chapter >= 0 ? "#chapter" + chapter : "#front")
                    }
                  >
                    核对原文 ↗
                  </Link>
                </div>
                {passage && (
                  <p>
                    {passage.slice(0, 360)}
                    {passage.length > 360 ? "…" : ""}
                  </p>
                )}
                {!values[i] && (
                  <p>没有可读取的结构化参数，请参阅规范正文或相关实例。</p>
                )}
                {i === 1 && !structured.length && found.length > 0 && (
                  <p>从英文正文提取的色值，具体用途请核对原文。</p>
                )}
                {i === 6 &&
                  Array.from(new Set(shadows)).map((v) => (
                    <div className="type" key={v}>
                      <div className="stage">
                        <div className="shadow" style={{ boxShadow: v }}>
                          原文阴影
                        </div>
                      </div>
                      <code>{v}</code>
                    </div>
                  ))}
                {i === 1 && (
                  <div className="swatches">
                    {colors.map(([key, color]) => (
                      <div key={key}>
                        <i style={{ backgroundColor: color }} />
                        <strong>{key}</strong>
                        <small>{color}</small>
                        <CopyText value={color} />
                      </div>
                    ))}
                  </div>
                )}
                {i === 2 && (
                  <>
                    <small>本机未安装指定字体时使用系统回退字体。</small>
                    {fonts.map(([k, v]) => (
                      <div className="type" key={k}>
                        <div
                          style={{
                            fontFamily: v.fontFamily,
                            fontSize: v.fontSize,
                            fontWeight: v.fontWeight,
                            lineHeight: v.lineHeight,
                            letterSpacing: v.letterSpacing,
                          }}
                        >
                          Design Aa 文字
                        </div>
                        <code>
                          {k} · {v.fontFamily} · {v.fontSize} / {v.lineHeight} ·{" "}
                          {v.fontWeight}
                        </code>
                      </div>
                    ))}
                  </>
                )}
                {[3, 6, 8, 9].includes(i) && <Demo index={i} />}
                {(i === 4 || i === 5) && (
                  <div className={i === 5 ? "radii" : ""}>
                    {vals.map(([key, val]) => (
                      <div key={key} className="measure">
                        <code>
                          {key} · {val}
                        </code>
                        <i
                          style={
                            i === 4 ? { width: val } : { borderRadius: val }
                          }
                        />
                      </div>
                    ))}
                  </div>
                )}
                {i === 7 && components.length > 0 && (
                  <ComponentSample entries={components} tokens={tokens} />
                )}
              </section>
            );
          })}
        </div>
      </div>
    </>
  );
}
