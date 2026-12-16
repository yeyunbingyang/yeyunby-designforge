"""用各套规范的配色绘制离线教学场景。"""

from html import escape
from random import Random
from math import sin, cos


def poster(slug, data, theme, selected=0):
    kind, title, *options = data["scene"]
    rng = Random(slug)
    bg, ink, accent, detail = theme
    a = "url(#fill)"
    shapes = []

    def rect(x, y, w, h, color, r=0, opacity=1):
        shapes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" opacity="{opacity}"/>'
        )

    def circle(x, y, radius, color, opacity=1):
        shapes.append(
            f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}" opacity="{opacity}"/>'
        )

    def path(d, color, line="none", width=1):
        shapes.append(
            f'<path d="{d}" fill="{color}" stroke="{line}" stroke-width="{width}"/>'
        )

    def label(x, y, s, size=17, color=ink, weight=500):
        shapes.append(
            f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" font-family="Segoe UI,Microsoft YaHei,sans-serif">{escape(s)}</text>'
        )

    rect(0, 0, 720, 500, bg)
    rect(0, 0, 720, 500, ink, opacity=0.065)
    if kind in ("sphere", "rings", "planet", "sunset", "film"):
        if kind == "sunset":
            for j, col in enumerate(
                ["#fff3df", "#ffdd87", "#ffb225", "#ff8305", "#f85411", "#fe3221"]
            ):
                rect(0, 84 * j, 720, 85, col)
            for j in range(15):
                rect(
                    48 * j, round(355 - 104 * sin(j * 0.49)), 49, 300, ink, opacity=0.88
                )
        elif kind == "rings":
            rect(0, 0, 720, 500, a, opacity=0.13)
            for j in range(45):
                angle = j * 0.07 + selected * 0.32
                shapes.append(
                    f'<ellipse cx="360" cy="250" rx="{132 + j * 2}" ry="{61 + j * 1.9}" transform="rotate({angle * 55} 360 250)" stroke="{accent if j < 25 else detail}" stroke-width="3" fill="none"/>'
                )
        elif kind == "planet":
            for j in range(160):
                circle(
                    rng.randrange(720),
                    rng.randrange(500),
                    rng.choice([0.6, 0.9, 1.3]),
                    ink,
                    rng.random(),
                )
            circle(468, 644, 480, "url(#orb)")
            path("M35 430 Q340 402 665 56", "none", ink, 1.5)
            circle(515, 201, 7, ink)
        elif kind == "film":
            rect(0, 0, 720, 500, "#101010")
            rect(0, 80, 720, 340, "url(#orb)")
            circle(406, 198, 70, "#fff")
            for j in range(4):
                path(
                    "M0 420 "
                    + " ".join(
                        f"L{k * 30} {int(240 + 34 * j + 36 * sin(k / 4 + j) + rng.random() * 14)}"
                        for k in range(25)
                    )
                    + " V420Z",
                    ["#999", "#666", "#454545", "#191919"][j],
                )
            label(36, 465, "REC   •   00:02:1" + str(selected), 16, "white")
        else:
            for i in range(3):
                x, y = rng.randrange(150, 570), rng.randrange(134, 370)
                circle(x, y, 155 - i * 28, "url(#orb)")
            for j in range(21):
                path(
                    f"M0 {340 + j * 7} Q240 {100 + j * 9} 720 {230 - j * 6}",
                    "none",
                    ink,
                    0.65,
                )
    elif kind == "car":
        rect(0, 0, 720, 500, a, opacity=0.22)
        for i in range(22):
            y = rng.randint(140, 343)
            rect(0, y, rng.randint(60, 670), rng.randint(1, 4), ink, opacity=0.16)
        label(
            45,
            124,
            data["label"].upper()[:13],
            min(92, 880 // len(data["label"])),
            ink,
            850,
        )
        path("M0 363H720V500H0Z", bg)
        path("M0 423L720 375M0 485L720 391", "none", detail, 2)
        path(
            "M58 335L76 276L178 253Q290 157 448 215L532 262Q656 277 673 325L663 354L58 361Z",
            a,
            ink,
            3,
        )
        path("M209 256Q315 178 438 224L497 262Z", bg, ink, 3)
        path(
            "M346 204L366 260M59 302L134 308M265 324L502 298M575 285L652 303",
            "none",
            ink,
            5,
        )
        for x in [184, 548]:
            circle(x, 350, 63, "#17181b")
            circle(x, 350, 47, "#c5c8ca")
            circle(x, 350, 39, "#1b1b1c")
            for j in range(10):
                path(
                    f"M{x} 350l{int(40 * sin(j * 0.628))} {int(40 * cos(j * 0.628))}",
                    "none",
                    "#bdbdbd",
                    4,
                )
            circle(x, 350, 10, accent)
    elif kind in ("phone", "laptop", "camera", "console", "chip", "cup", "sport"):
        rect(0, 0, 720, 500, a, opacity=0.23)
        circle(367, 255, 210, a, 0.5)
        if kind == "phone":
            for i in range(2):
                shapes.append(
                    f'<g transform="translate({160 + 170 * i} {74 - i * 35}) rotate({12 - i * 19} 103 184)">'
                )
                rect(0, 0, 206, 370, "#202124", 28)
                rect(6, 6, 194, 358, "url(#orb)" if i else detail, 23)
                if i:
                    rect(68, 16, 70, 17, "#151515", 10)
                    label(33, 112, "09:41", 51, "white", 600)
                else:
                    for x, y in [(42, 44), (98, 76), (42, 108)]:
                        circle(x, y, 28, "#aaa")
                        circle(x, y, 24, "#17181b")
                        circle(x, y, 13, "#334658")
                        circle(x - 6, y - 6, 4, "#bacad8")
                shapes.append("</g>")
        elif kind == "laptop":
            rect(102, 82, 516, 326, "#16171b", 17)
            rect(114, 94, 492, 299, "url(#orb)", 6)
            rect(49, 404, 622, 18, "#c6cbd2", 8)
            rect(308, 404, 104, 7, "#88929a", 3)
        elif kind == "camera":
            rect(116, 157, 488, 205, ink, 44)
            rect(161, 129, 143, 35, ink, 9)
            for j in range(12):
                circle(
                    411,
                    256,
                    139 - 10 * j,
                    ["#191a20", "#50515b", "#0a0c11", "#21242d"][j % 4],
                )
            circle(402, 246, 47, "url(#orb)", 0.5)
            circle(392, 229, 10, "#fff", 0.6)
            circle(174, 211, 11, accent)
        elif kind == "console":
            path(
                "M163 192Q190 121 300 165H427Q535 106 566 210L627 370Q624 445 545 419L462 326H261L176 420Q104 442 97 363Z",
                bg,
                ink,
                6,
            )
            rect(195, 209, 29, 95, ink, 4)
            rect(162, 242, 95, 29, ink, 4)
            for x, y, c in [
                (510, 213, accent),
                (549, 250, detail),
                (510, 287, ink),
                (471, 250, accent),
            ]:
                circle(x, y, 17, c)
            rect(305, 201, 110, 69, a, 10)
        elif kind == "chip":
            for i in range(25):
                for d in [0, 1]:
                    rect(0, 140 + i * 10, 720, 3, accent, opacity=0.65)
                    rect(240 + i * 10, 0, 3, 500, accent, opacity=0.6)
            for i in range(4):
                rect(
                    200 + i * 15,
                    90 + i * 15,
                    320 - i * 30,
                    320 - i * 30,
                    [accent, bg, detail, bg][i],
                    7,
                )
            label(268, 269, "GPU", 80, ink, 800)
        elif kind == "cup":
            path("M234 114H486L447 428H273Z", "#fffaf4", ink, 3)
            rect(217, 93, 286, 35, accent, 8)
            rect(235, 68, 250, 32, accent, 11)
            path("M244 204H476L461 342H259Z", accent)
            circle(360, 270, 43, "#fffaf4")
            path("M349 301Q398 277 374 239Q319 255 349 301Z", accent)
        else:
            for i in range(6):
                path(
                    f"M-15 {110 + i * 75}Q315 {477 + i * 47} 755 {20 + i * 43}",
                    "none",
                    ink,
                    4,
                )
            circle(341, 170, 32, ink)
            path(
                "M337 208L264 292L184 304M284 267L367 300L402 388M304 240L390 249L445 203M327 212L238 175L185 211",
                "none",
                ink,
                25,
            )
    elif kind in ("blocks", "wave"):
        if kind == "wave":
            rect(0, 0, 720, 500, "url(#orb)", opacity=0.36)
            for i in range(76):
                h = int(25 + abs(sin(i * 0.114 + selected)) * rng.randrange(48, 314))
                rect(57 + i * 8, 250 - h / 2, 5, h, ink, 3)
        else:
            palette = (
                [accent, detail]
                + list(
                    dict.fromkeys(
                        v
                        for v in data["colors"].values()
                        if v.startswith("#") and v[1:3] != v[3:5]
                    )
                )[:7]
                + [ink]
            )
            for j in range(3):
                for i in range(4):
                    x, y = 36 + i * 164, 39 + j * 144
                    col = rng.choice(palette)
                    rect(x, y, 155, 134, col, rng.choice([2, 15, 47]))
                    if (i + j) % 3 == 1:
                        circle(x + 77, y + 67, 46, bg, 0.86)
                    elif (i + j) % 3 == 2:
                        path(f"M{x + 20} {y + 109}l58 -90 58 90Z", bg)
                    else:
                        label(x + 23, y + 95, "Aa", 65, bg, 800)
    elif kind == "news":
        rect(34, 36, 652, 4, ink)
        label(35, 117, data["label"][:14], 64, ink, 900)
        rect(34, 140, 652, 2, ink)
        rect(34, 166, 375, 255, a)
        circle(251, 286, 85, ink, 0.86)
        path("M34 420L176 218L317 420Z", detail)
        for j in range(3):
            label(438, 191 + j * 91, options[j], 22, ink, 700)
            for k in range(2):
                rect(439, 210 + k * 11 + j * 91, 210 - k * 56, 4, ink, opacity=0.47)
    else:
        rect(0, 0, 720, 500, a, opacity=0.25)
        rect(61, 59, 598, 391, bg, 18)
        for j in range(3):
            circle(96 + j * 21, 90, 6, [accent, detail, ink][j])
        rect(61, 117, 598, 1, ink, opacity=0.3)
        if kind == "terminal":
            for j, cmd in enumerate(
                [
                    "$ " + slug.split(".")[0] + "  --help",
                    "  › workspace / local",
                    "  › build complete",
                    "  ✓ ready",
                    "$_",
                ]
            ):
                label(98, 183 + j * 51, cmd, 24, ink if j != 3 else accent, 600)
        elif kind == "calendar":
            label(104, 168, "December    2026", 25, ink, 650)
            for i in range(31):
                x, y = 125 + i % 7 * 75, 219 + i // 7 * 47
                if i == 13 + selected:
                    circle(x + 10, y - 7, 22, accent)
                label(x, y, str(i + 1), 19, bg if i == 13 + selected else ink)
        elif kind == "plot":
            label(103, 181, options[selected], 28, ink, 700)
            for j in range(4):
                rect(104, 238 + j * 51, 509, 1, ink, opacity=0.22)
            points = " ".join(
                f"L{107 + 16 * j} {rng.randrange(300, 373) - int(2.8 * j) - selected * 10}"
                for j in range(32)
            )
            path("M104 338 " + points, "none", accent, 5)
        elif kind == "chat":
            for j in range(3):
                x, y = 105 + (j % 2) * 115, 154 + j * 90
                circle(x + 19, y + 23, 21, [detail, accent, ink][j])
                rect(x + 60, y, 313, 54, ink, 15, 0.09)
                label(x + 80, y + 35, options[j], 19)
        else:
            label(107, 194, title, 36, ink, 750)
            for j in range(6):
                rect(108, 235 + 28 * j, rng.randint(280, 490), 10, ink, 4, 0.18)
            rect(104, 231 + selected * 28, 270, 18, accent, 6, 0.54)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 500" role="img" aria-label="{title}示意图">'
        f'<defs><linearGradient id="fill" x2=".85" y2=".68"><stop stop-color="{accent}"/><stop offset="1" stop-color="{detail}"/></linearGradient>'
        f'<radialGradient id="orb" cx=".26" cy=".26" r=".8"><stop stop-color="#fff"/><stop offset=".36" stop-color="{detail}"/><stop offset=".78" stop-color="{accent}"/><stop offset="1" stop-color="{bg}"/></radialGradient></defs>'
        + "".join(shapes)
        + "</svg>"
    )
