const base = import.meta.env.VITE_API_BASE_URL ?? "/api/v1";
export type Entry = {
  id: string;
  kind: string;
  slug: string;
  title: string;
  summary: string;
  category: string;
  tags: string[];
  gaps: string[];
  favorite: boolean;
  updated_at: string;
  cover_id?: string;
  status: string;
};
export type AssetFile = { id: string; path: string; role: string };
export type Detail = Entry & {
  files: AssetFile[];
  attributes: {
    brand?: string;
    styleName?: string;
    aliases?: string[];
    overview?: string;
    schemaVersion?: number;
    version?: { asset?: number };
    sync?: { status?: string };
  };
  sources: { origin: string; owner?: string; license?: string }[];
  related: Pick<Entry, "id" | "kind" | "title">[];
};
async function request(path: string, options?: RequestInit) {
  const response = await fetch(base + path, options);
  if (!response.ok)
    throw Error(
      response.status === 409
        ? "文件已变动，请重新索引"
        : response.status === 404
          ? "资源不存在"
          : "服务请求失败 · " + response.status,
    );
  return response;
}
export async function catalog(q = ""): Promise<Entry[]> {
  const result: Entry[] = [];
  for (let page = 1; ; page++) {
    const { items, total } = await (
      await request(
        "/resources?limit=100&page=" + page + "&q=" + encodeURIComponent(q),
      )
    ).json();
    result.push(...items);
    if (!items.length || result.length >= total) return result;
  }
}
export async function detail(id: string): Promise<Detail> {
  return (await request("/resources/" + encodeURIComponent(id))).json();
}
export async function favorite(item: Entry): Promise<Detail> {
  return (
    await request("/resources/" + item.id, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ favorite: !item.favorite }),
    })
  ).json();
}
export function fileUrl(id: string, query = "") {
  return base + "/files/" + id + query;
}
export function packageUrl(id: string) {
  return base + "/resources/" + encodeURIComponent(id) + "/package";
}
export async function read(file: AssetFile) {
  const bytes = await (await request("/files/" + file.id)).arrayBuffer();
  return new TextDecoder("utf-8", { ignoreBOM: true }).decode(bytes);
}
export async function reindex() {
  const { id } = await (
    await request("/catalog/reindex", { method: "POST" })
  ).json();
  for (;;) {
    await new Promise((resolve) => setTimeout(resolve, 600));
    const job = await (await request("/jobs/" + id)).json();
    if (job.status === "completed") return job.counts.resources;
    if (job.status === "failed") throw Error(job.logs.at(-1));
  }
}
