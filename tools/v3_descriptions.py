"""从英文与逐行对应的译稿中提取参数页、阅读页共用的说明。"""
import re

HINTS = (
    r"design|system|visual|brand",
    r"primary|palette|accent|brand",
    r"weight|font|typeface|tracking",
    r"column|grid|width|container|breakpoint|sidebar",
    r"spacing|gutter|padding|gap|margin|base unit|scale:",
    r"radius|rounded|corner|pill",
    r"shadow|depth|elevation|flat",
    r"button|cta|card|input",
)


def descriptions(en, zh, indices):
    chapters = re.split(r"^## .+\n", en, flags=re.M)[1:]
    translations = re.split(r"^## .+\n", zh, flags=re.M)[1:]
    result = []
    for category, (hint, i) in enumerate(zip(HINTS, indices, strict=True)):
        source = chapters[i].strip().splitlines()
        # 中文导读与参数速查表只在中文章首，保留其后逐行对应的正文。
        target = translations[i].strip().splitlines()[-len(source):]
        candidates = []
        section = ""
        for a, b in zip(source, target, strict=True):
            if a.startswith("### "):
                section = a.lower()
            if a.startswith(">") or len(a) < 22 or not re.search("[一-鿿]", b):
                continue
            if not re.search(r"[a-zA-Z]{3}", a):
                continue
            preferred = {3: "grid", 4: "spacing", 5: "radius"}.get(category)
            score = (not any(pair[0] == a.strip() for pair in result),
                     bool(preferred and preferred in section and not a.startswith("###")),
                     bool(re.search(hint, a, re.I)), not a.startswith(("#", "|")),
                     48 <= len(a) <= 240, not a.endswith(":"))
            candidates.append((score, [a.strip(), b.strip()]))
        if not candidates:
            raise ValueError(f"第 {i+1} 章没有可对应的说明")
        result.append(max(candidates, key=lambda item: item[0])[1])
    return result
