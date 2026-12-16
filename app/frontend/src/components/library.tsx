import { createContext, useContext, useState, useRef } from "react";
import { Bookmark, Check, Copy, ImageOff, X } from "lucide-react";
import { Entry, fileUrl } from "../services/api";
export const Library = createContext<{
  items: Entry[];
  recent: string[];
  mark: (item: Entry) => Promise<void>;
  visit: (id: string) => void;
  notify: (msg: string) => void;
}>(null!);
export const useLibrary = () => useContext(Library);
export const brand = (item: Entry) =>
  item.kind === "design_system" ? item.title.split(" · ").at(-1)! : item.title;
export const route = (item: Pick<Entry, "kind" | "id">) =>
  (item.kind === "design_system" ? "/design-systems/" : "/asset/") + item.id;
// 兼容合并前单独收藏的风格记录，新增收藏只写入对应系统。
export function savedEntries(item: Entry, items: Entry[]) {
  if (item.kind !== "design_system") return item.favorite ? [item] : [];
  return items.filter((r) => r.favorite && (r.id === item.id ||
    (r.kind === "design_style" && r.slug === item.slug)));
}
export function Save({ item }: { item: Entry }) {
  const [busy, set] = useState(false);
  const { mark, items } = useLibrary();
  const saved = savedEntries(item, items);
  const selected = saved.length > 0;
  const label = (selected ? "取消收藏" : "收藏") + " " + item.title;
  return (
    <button
      className={"icon save " + (selected ? "on" : "")}
      title={label}
      aria-label={label}
      aria-pressed={selected}
      disabled={busy}
      onClick={async () => {
        set(true);
        try {
          for (const row of selected ? saved : [item]) await mark(row);
        } finally {
          set(false);
        }
      }}
    >
      <Bookmark size={17} fill={selected ? "currentColor" : "none"} />
    </button>
  );
}
export function Cover({ item }: { item: Entry }) {
  const [error, set] = useState(false);
  return item.cover_id && !error ? (
    <img
      className="cover"
      loading="lazy"
      alt={brand(item) + " 样张"}
      src={fileUrl(item.cover_id, "?thumbnail=true")}
      onLoad={(e) => {
        const im = e.currentTarget;
          if (im.naturalWidth === 1440 && im.naturalHeight === 900) {
            im.classList.add("homeCover");
          }
        if (im.naturalWidth / im.naturalHeight > 1.94) {
          const ctx = document.createElement("canvas").getContext("2d");
          if (ctx) {
            ctx.canvas.height = im.naturalHeight;
            ctx.drawImage(im, 0, 0);
            const [r, g, b] = ctx.getImageData(
              2,
              Math.floor(im.naturalHeight / 2),
              1,
              1,
            ).data;
            im.style.backgroundColor = "rgb(" + [r, g, b].join(",") + ")";
          }
          im.style.objectFit = "contain";
          im.style.objectPosition = "center";
        }
      }}
      onError={() => set(true)}
    />
  ) : (
    <div className="noCover">
      <ImageOff />
      暂无样张
    </div>
  );
}
export function CopyText({
  value,
  label = "复制",
  primary = false,
}: {
  value: string;
  label?: string;
  primary?: boolean;
}) {
  const [done, set] = useState(false);
  const dialog = useRef<HTMLDialogElement>(null);
  async function copy() {
    try {
      await navigator.clipboard.writeText(value);
      set(true);
      setTimeout(() => set(false), 1600);
    } catch {
      dialog.current?.showModal();
      dialog.current?.querySelector("textarea")?.select();
    }
  }
  return (
    <>
      <button
        className={primary ? "primary" : "btn"}
        disabled={!value}
        title={value ? label : "缺少英文原件"}
        onClick={copy}
      >
        {done ? <Check /> : <Copy />}
        {done ? "已复制" : label}
      </button>
      <dialog ref={dialog}>
        <button
          className="icon"
          aria-label="关闭"
          onClick={() => dialog.current?.close()}
        >
          <X />
        </button>
        <p>请手动复制所选内容</p>
        <textarea value={value} readOnly />
      </dialog>
    </>
  );
}
export function Empty({ text, reset }: { text: string; reset?: () => void }) {
  return (
    <div className="empty" role="status">
      {text}
      {reset && (
        <button className="btn" onClick={reset}>
          清除筛选
        </button>
      )}
    </div>
  );
}
