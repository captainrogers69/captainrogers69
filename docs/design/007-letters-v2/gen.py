"""Mockup for the profile README, design 007 (003 after a blind review): MAYANK spelled in six apps, YADAV spelled in a year of days.

Nothing here is live. Real screens come from the portfolio repo beside this one.
Font: Archivo (SIL Open Font License).
"""
import base64
import json
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCREENS = ROOT.parent / "captainrogers69.github.io/assets/img/screens"
data = json.loads((ROOT / "data/contributions.json").read_text())
INK, WHITE = "#101114", "#ffffff"


def b64(p):
    return base64.b64encode(p.read_bytes()).decode()


FONT = b64(HERE / "Archivo.woff2")
n = 0


def shot(name, x, y, w, ratio, rot=0, rx=.1, delay=0.0):
    """A real app screen, rounded, optionally leaning. ratio = height / width."""
    global n
    n += 1
    h = w * ratio
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><g class="up" style="animation-delay:{delay}s">'
            f'<clipPath id="s{n}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * rx}"/></clipPath>'
            f'<image href="data:image/webp;base64,{b64(SCREENS / (name + ".webp"))}" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMin slice" clip-path="url(#s{n})"/></g></g>')


def poly(pts, fill):
    return f'<path d="M{"L".join(f"{x} {y}" for x, y in pts)}Z" fill="{fill}"/>'


def text(x, y, size, s, fill, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{-size * .025:.2f}">{s}</text>')


def save(name, w, h, bg, body, label):
    (HERE / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><style>'
        f'@font-face{{font-family:A;src:url(data:font/woff2;base64,{FONT})}}text{{font-family:A,system-ui,sans-serif;font-weight:700}}'
        '@media (prefers-reduced-motion:no-preference){.up{animation:up .9s cubic-bezier(.16,1,.3,1) backwards}}'
        f'@keyframes up{{from{{transform:translateY(60px)}}}}</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


# ---------- MAYANK: one tile per app, 400 x 500, each letter stands on the bottom edge ----------
L, R, T, B = 24, 376, 100, 500


def letter_m(c):
    return (poly([(L, B), (L, T), (L + 90, T), (L + 90, B)], c) + poly([(R - 90, B), (R - 90, T), (R, T), (R, B)], c)
            + poly([(L + 20, T), (L + 104, T), (200, 262), (R - 104, T), (R - 20, T), (242, 372), (158, 372)], c)
            + shot("weave-phone-up-next", 122, 300, 156, 1428 / 700))


def letter_a_legs(c):
    return (poly([(L, B), (152, T), (248, T), (124, B)], c) + poly([(110, 352), (300, 352), (300, 420), (90, 420)], c)
            + shot("ae1-1", 190, 106, 140, 3.2, -17.5, delay=.12))


def letter_y(c):
    return (poly([(L, T), (L + 108, T), (200, 236), (R - 108, T), (R, T), (248, 330), (248, B), (152, B), (152, 330)], c)
            + shot("dume-music", 14, 338, 372, 585 / 2066, 0, rx=.05, delay=.2))


def letter_a_map(c):
    a = f"M144 {T}H256L{R} {B}H{R - 100}L254 424H146L{L + 100} {B}H{L}ZM200 208L166 338H234Z"
    return (f'<clipPath id="a"><path clip-rule="evenodd" d="{a}"/></clipPath><path fill-rule="evenodd" d="{a}" fill="{c}"/>'
            f'<g clip-path="url(#a)">' + shot("toskie-nearby", 10, -96, 380, 834 / 443, rx=0) + "</g>")


def letter_n(c):
    return (poly([(L, B), (L, T), (L + 88, T), (L + 88, B)], c) + poly([(R - 88, B), (R - 88, T), (R, T), (R, B)], c)
            + f'<clipPath id="n"><path d="M{L} {T}H{L + 112}L{R} {B}H{R - 112}Z"/></clipPath><g clip-path="url(#n)">'
            + shot("go2home-3", -10, 60, 420, 975 / 547, rx=0) + "</g>")


def letter_k(c):
    return (poly([(186, 282), (272, T), (R + 4, T), (268, 300), (R + 8, B), (R - 104, B), (186, 330)], c)
            + shot("intelligere2-2", L, T, 178, 995 / 441, delay=.16))


# file, app, what I did, field, label colour, letter colour, letter. A new app takes the next letter.
TILES = [("m-weave", "Weave", "My own app", "#ffc933", INK, INK, letter_m),
         ("a-allevents", "AllEvents", "I led search", "#ff5b3a", INK, INK, letter_a_legs),
         ("y-dume", "DUM-E", "My own app", "#ffb3d1", INK, "#3a1030", letter_y),
         ("a-toskie", "Toskie", "Product engineer", "#14213d", WHITE, "#d9b8f0", letter_a_map),
         ("n-go2homes", "Go2Homes", "Product engineer", "#c9b6ff", INK, "#4a1f86", letter_n),
         ("k-intelligere", "Intelligere", "Product engineer", "#12a594", INK, WHITE, letter_k)]


def arrow(size, fg, bg):
    """Says "this opens something" on every tile."""
    x, y, k = R - size, 22, size / 46
    return (f'<circle cx="{x + size / 2}" cy="{y + size / 2}" r="{size / 2}" fill="{fg}"/><path transform="translate({x} {y}) scale({k})" '
            f'd="M16 30L30 16M19 16H30V27" fill="none" stroke="{bg}" stroke-width="4.5"/>')


for f, name, role, bg, fg, c, draw in TILES:
    alt = f"{name}. {role}. Opens the app's page."
    save(f"{f}.svg", 400, 500, bg, draw(c) + text(L, 50, 36, name, fg) + text(L, 82, 25, role, fg) + arrow(46, fg, bg), alt)
    save(f"{f}-s.svg", 400, 530, bg, f'<g transform="translate(0 30)">{draw(c)}</g>' + text(L, 60, 50, name, fg) + text(L, 108, 40, role, fg), alt)

# ---------- YADAV: 5 letters x 9 weeks + 4 gaps x 2 weeks = the 53 weeks of the calendar ----------
GLYPH = {"Y": ["##.....##", "###...###", ".###.###.", "..#####..", "...###...", "...###...", "...###..."],
         "A": ["...###...", "..#####..", ".###.###.", ".##...##.", "#########", "#########", "##.....##"],
         "D": ["#######..", "########.", "##....###", "##.....##", "##....###", "########.", "#######.."],
         "V": ["##.....##", "##.....##", "###...###", ".##...##.", ".###.###.", "..#####..", "...###..."]}
ON = ["..".join(GLYPH[ch][r] for ch in "YADAV") for r in range(7)]


def year(x, y, step):
    days = data["days"]
    first = date.fromisoformat(days[0]["date"])
    sunday = first.toordinal() - (first.weekday() + 1) % 7
    lv = {divmod(date.fromisoformat(d["date"]).toordinal() - sunday, 7): d["level"] for d in days}
    out = []
    for c in range(53):
        for r in range(7):
            level, on = min(lv.get((c, r), 0), 4), ON[r][c] == "#"
            s = step * (.9 if on else .26)
            fill = (["#7d5f2a", "#ffd866", "#ffc933", "#ff9a3a", "#ff5b3a"] if on else ["#3a3f49"] + ["#8a7440"] * 4)[level]
            out.append(f'<rect x="{x + c * step + (step - s) / 2:.1f}" y="{y + r * step + (step - s) / 2:.1f}" '
                       f'width="{s:.1f}" height="{s:.1f}" rx="{s * .16:.1f}" fill="{fill}"/>')
    return "".join(out)


total = f'{data["stats"]["total"]:,}'
save("yadav.svg", 1200, 330, INK, year(24, 34, 1152 / 53)
     + text(24, 246, 40, "My last year on GitHub, drawn as my surname.", WHITE)
     + text(24, 292, 27, f"{total} contributions. The brighter the square, the busier the day.", "#c3c8d1"),
     f"Yadav, drawn from {total} contributions in the last year")
save("yadav-s.svg", 400, 176, INK, year(8, 18, 384 / 53)
     + text(10, 112, 23, "My last year on GitHub", WHITE) + text(10, 146, 18, f"{total} contributions. Brighter is busier.", "#c3c8d1"),
     f"Yadav, drawn from {total} contributions in the last year")

PLAY = "https://play.google.com/store/apps/details?id="
LINKS = ["https://weave.mayank-mobiledev.in", PLAY + "com.amitech.allevents", "https://dume.mayank-mobiledev.in",
         PLAY + "com.toskie.app", PLAY + "com.rogers.go2homes", PLAY + "com.app.intelligere"]


def pic(url, f, width, alt, small=True):
    src = f'<source media="(max-width: 768px)" srcset="{f}-s.svg">' if small else ""
    return f'<a href="{url}"><picture>{src}<img src="{f}.svg" width="{width}" align="top" alt="{alt}"></picture></a>'


GH = "https://github.com/captainrogers69/"
MAIL = re.search(r'mailto:[^"\')\s]+', (ROOT / "README.md").read_text()).group()  # same link the live README has

# ---------- IDBABA: the product on top (Microsoft Store), how it is wired below (design notes on GitHub) ----------
# Screens are crops of the public store screenshot, which uses sample guests.
TEAL, DARK = "#12a594", "#073b35"


def window(f, x, y, w, ratio, rx):
    return (f'<clipPath id="w"><rect x="{x}" y="{y}" width="{w}" height="{w * ratio + 40:.1f}" rx="{rx}"/></clipPath><g class="up"><image '
            f'href="data:image/webp;base64,{b64(HERE / f)}" x="{x}" y="{y}" width="{w}" height="{w * ratio:.1f}" clip-path="url(#w)"/></g>')


STEPS = [(DARK, WHITE, "ID reader", "speaks 32-bit .NET"), ("#ffc933", INK, "My helper", "turns it into JSON"), ("#c9b6ff", INK, "Windows app", "written in Flutter")]
APP_ALT = "IDBABA, hotel check-in on the Microsoft Store. Scan the ID and the form fills itself."
HOW_ALT = "How it works: the ID reader speaks 32-bit .NET, my helper turns it into JSON, the Windows app is written in Flutter. Opens the design notes."
save("idbaba.svg", 1200, 682, TEAL, text(24, 50, 36, "IDBABA", INK) + text(24, 84, 26, "Hotel check-in, on the Microsoft Store", INK)
     + text(24, 172, 74, "Scan the ID. The form fills itself.", INK) + f'<g transform="translate({1176 - R} 0)">{arrow(56, INK, TEAL)}</g>'
     + window("idbaba-window.webp", 24, 222, 1152, 560 / 1398, 14), APP_ALT)
save("idbaba-s.svg", 400, 318, TEAL, text(10, 28, 20, "IDBABA", INK) + text(10, 49, 16, "Hotel check-in, on the Microsoft Store", INK)
     + text(10, 90, 32, "Scan the ID.", INK) + text(10, 124, 32, "The form fills itself.", INK)
     + window("idbaba-form.webp", 10, 146, 380, 458 / 1008, 8), APP_ALT)
save("idbaba-how.svg", 1200, 150, DARK, "".join(f'<rect x="{k * 400}" width="401" height="150" fill="{bg}"/>' + text(k * 400 + 24, 70, 40, a, fg)
     + text(k * 400 + 24, 108, 27, b, fg) for k, (bg, fg, a, b) in enumerate(STEPS)) + f'<g transform="translate({1176 - R} 0)">{arrow(46, INK, "#c9b6ff")}</g>', HOW_ALT)
save("idbaba-how-s.svg", 400, 186, DARK, "".join(f'<rect y="{k * 62}" width="400" height="63" fill="{bg}"/>' + text(10, k * 62 + 38, 21, a, fg)
     + text(156, k * 62 + 38, 18, b, fg) for k, (bg, fg, a, b) in enumerate(STEPS)), HOW_ALT)

CONTACT = [(MAIL, "l-mail", "Email me", "#ffc933"), ("https://linkedin.com/in/mayank-mobiledev", "l-in", "LinkedIn", "#c9b6ff"),
           ("https://x.com/captainroger69", "l-x", "X", "#ffb3d1"), ("https://mayank-mobiledev.in", "l-site", "Website", "#ff5b3a")]
for _, f, label, bg in CONTACT:
    save(f"{f}.svg", 300, 120, bg, text(150, 74, 40, label, INK, "middle"), label)
    save(f"{f}-s.svg", 300, 180, bg, text(150, 110, 58, label, INK, "middle"), label)

ART = ("".join(pic(u, t[0], "33.33%", f"{t[1]}: {t[2]}") for u, t in zip(LINKS, TILES))
       + pic("https://mayank-mobiledev.in", "yadav", "100%", f"Yadav, drawn from {total} contributions in the last year"))
W, AE, D, TO, G, I = LINKS
(HERE / "README.md").write_text(f"""# Hi, I'm Mayank, a senior mobile engineer at CodeVIT.

My first name is spelled in apps I've worked on. Tap a letter to open one.

<p>{ART}</p>

[Weave]({W}) and [DUM-E]({D}) are my own. I led search at [AllEvents]({AE}), where downloads passed 450k in my time there, and I'm a product engineer on [Toskie]({TO}), [Go2Homes]({G}) and [Intelligere]({I}). Mostly Flutter on Android, iOS, Mac and Windows, with Node.js and TypeScript behind it.

<p>{pic("https://apps.microsoft.com/detail/9nzz5j28gbm2", "idbaba", "100%", APP_ALT)}{pic(GH + "idgtb-releases", "idbaba-how", "100%", HOW_ALT)}</p>

When a Flutter plugin I need falls behind, I patch it. Take my forks of [uni_links]({GH}uni_links), [flutter_notification_listener]({GH}flutter_notification_listener) or [web_browser]({GH}web_browser) if you're stuck on the same thing.

<p>{"".join(pic(u, f, "25%", label) for u, f, label, _ in CONTACT)}</p>
""")
print(sum(p.stat().st_size for p in HERE.glob("*.svg") if not p.stem.endswith("-s")) // 1024, "KB desktop")
