import type { Detail, Entry } from "./api";

type StaticItem = Detail & {
  search_text: string;
  files: (Detail["files"][number] & { url: string })[];
};

const root = new URL(import.meta.env.BASE_URL, document.baseURI);
export const storagePrefix = "designforge:" + root.pathname + ":";
const savedKey = storagePrefix + "favorites";
let snapshot: Promise<StaticItem[]> | undefined;
const urls = new Map<string, string>();

async function load() {
  const response = await fetch(new URL("catalog.json", root), { cache: "no-cache" });
  if (!response.ok) throw Error("在线目录读取失败");
  const items: StaticItem[] = await response.json();
  urls.clear();
  for (const item of items) {
    for (const file of item.files) urls.set(file.id, new URL(file.url, root).href);
    if (item.kind === "design_system")
      urls.set(item.id, new URL("packages/" + encodeURIComponent(item.slug) + ".zip", root).href);
  }
  return items;
}

function index() {
  return snapshot ??= load().catch((error) => {
    snapshot = undefined;
    throw error;
  });
}

function saved() {
  try {
    const ids: unknown = JSON.parse(localStorage.getItem(savedKey) || "[]");
    if (Array.isArray(ids)) return new Set<string>(ids.filter((v) => typeof v === "string"));
  } catch {
    // 禁用存储时仍允许浏览与下载。
  }
  return new Set<string>();
}

export async function list(q: string) {
  const items = await index();
  const terms = q.normalize("NFKC").toLowerCase().split(/\s+/).filter(Boolean);
  const ids = saved();
  return items.filter((row) => terms.every((term) => row.search_text.includes(term)))
    .map((row) => ({ ...row, favorite: ids.has(row.id) }));
}

export async function get(id: string) {
  const row = (await index()).find((item) => item.id === id);
  if (!row) throw Error("在线目录中找不到此资源");
  return { ...row, favorite: saved().has(id) };
}

export async function toggle(item: Entry) {
  const row = await get(item.id);
  const ids = saved();
  if (item.favorite) ids.delete(item.id);
  else ids.add(item.id);
  localStorage.setItem(savedKey, JSON.stringify([...ids]));
  return { ...row, favorite: ids.has(item.id) };
}

export function url(id: string) {
  const value = urls.get(id);
  if (!value) throw Error("未找到资源地址");
  return value;
}

export async function refresh() {
  snapshot = undefined;
  return (await index()).length;
}
