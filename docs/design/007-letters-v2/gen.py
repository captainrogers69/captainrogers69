"""Mockup for the profile README, design 007 (003 after a blind review): MAYANK spelled in six apps, YADAV spelled in a year of days.

Nothing here is live. screen-*.webp are whole screens from each app's own store art or site.
Font: Archivo (SIL Open Font License).
"""
import base64
import json
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
data = json.loads((ROOT / "data/contributions.json").read_text())
INK, WHITE = "#101114", "#ffffff"


def b64(p):
    return base64.b64encode(p.read_bytes()).decode()


FONT = b64(HERE / "Archivo.woff2")
def text(x, y, size, s, fill, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{-size * .025:.2f}">{s}</text>')


def save(name, w, h, bg, body, label):
    (HERE / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><style>'
        f'@font-face{{font-family:A;src:url(data:font/woff2;base64,{FONT})}}text{{font-family:A,system-ui,sans-serif;font-weight:700}}'
        '@media (prefers-reduced-motion:no-preference){.up{animation:up .9s cubic-bezier(.16,1,.3,1) backwards}}'
        f'@keyframes up{{from{{transform:translateY(60px)}}}}</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


# ---------- MAYANK: one tile per app, 400 x 590. A whole phone is one stroke of each letter, its frame in the letter's colour ----------
L, R, T, B = 24, 376, 104, 590


def poly(pts, fill):
    return f'<path d="M{"L".join(f"{x} {y}" for x, y in pts)}Z" fill="{fill}"/>'


def img(name, x, y, w, h, rx, key):
    return (f'<clipPath id="{key}"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{rx}"/></clipPath><image href="data:image/webp;base64,'
            f'{b64(HERE / f"{name}.webp")}" x="{x}" y="{y}" width="{w}" height="{h:.1f}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{key})"/>')


def phone(name, x, y, w, c, rot=0):
    """A whole phone, w wide including its frame. Nothing on the screen is cropped except by the tile's bottom edge."""
    f, sw = 8, w - 16
    h = sw * 2.165
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2 + f:.1f})"><g class="up"><rect x="{x}" y="{y}" width="{w}" height="{h + 2 * f:.1f}" rx="{w * .15:.1f}" fill="{c}"/>'
            + img(name, x + f, y + f, sw, h, round(sw * .125, 1), "p") + "</g></g>")


def letter_m(c):
    return (poly([(L, B), (L, T), (112, T), (200, 236), (288, T), (R, T), (R, B)], c) + phone("screen-weave", 88, 244, 224, c))


def letter_a(name, c, flip=False):
    """One solid leg and the bar, one leaning phone. flip puts the phone on the left leg."""
    m = (lambda x: 400 - x) if flip else (lambda x: x)
    leg = poly([(m(8), B), (m(102), 200), (m(190), 200), (m(98), B)], c) + poly([(m(60), 448), (m(230), 448), (m(230), 514), (m(40), 514)], c)
    return leg + phone(name, m(238) - 108, 122, 216, c, 13 if flip else -13)


def letter_y(c):
    return (poly([(L, T), (138, T), (200, 214), (262, T), (R, T), (250, 312), (250, B), (150, B), (150, 312)], c)
            + "".join(f'<g class="up" style="animation-delay:{k * .1:.1f}s">{img(f, 8, y, 384, 384 * 585 / 2066, 18, f"d{k}")}</g>'
                      for k, (f, y) in enumerate((("screen-dume-music", 306), ("screen-dume-shelf", 434)))))


def letter_n(c):
    return (poly([(L, B), (L, T), (112, T), (R - 84, 432), (R - 84, T), (R, T), (R, B), (288, B), (L + 84, 262), (L + 84, B)], c)
            + phone("screen-allevents", 104, 130, 192, c, -17))


def letter_k(c):
    return (poly([(230, 330), (290, T), (R + 10, T), (296, 340), (R + 14, B), (290, B), (230, 420)], c) + phone("screen-intelligere", L, T, 226, c))


# file, app, what I did, field, label colour, letter colour, letter. A new app takes the next letter.
TILES = [("m-weave", "Weave", "My own app", "#ffc933", INK, INK, letter_m),
         ("a-go2homes", "Go2Homes", "Product engineer", "#c9b6ff", INK, "#4a1f86", lambda c: letter_a("screen-go2homes", c)),
         ("y-dume", "DUM-E", "My own app", "#ffb3d1", INK, "#3a1030", letter_y),
         ("a-toskie", "Toskie", "Product engineer", "#14213d", WHITE, "#d9b8f0", lambda c: letter_a("screen-toskie", c, True)),
         ("n-allevents", "AllEvents", "Mobile engineer", "#ff5b3a", INK, INK, letter_n),
         ("k-intelligere", "Intelligere", "Product engineer", "#12a594", INK, "#073b35", letter_k)]


def arrow(size, fg, bg):
    """Says "this opens something" on every tile."""
    x, y, k = R - size, 22, size / 46
    return (f'<circle cx="{x + size / 2}" cy="{y + size / 2}" r="{size / 2}" fill="{fg}"/><path transform="translate({x} {y}) scale({k})" '
            f'd="M16 30L30 16M19 16H30V27" fill="none" stroke="{bg}" stroke-width="4.5"/>')


for f, name, role, bg, fg, c, draw in TILES:
    alt = f"{name}. {role}. Opens the app's page."
    save(f"{f}.svg", 400, B, bg, draw(c) + text(L, 50, 36, name, fg) + text(L, 82, 25, role, fg) + arrow(46, fg, bg), alt)
    save(f"{f}-s.svg", 400, B + 28, bg, f'<g transform="translate(0 28)">{draw(c)}</g>' + text(L, 60, 50, name, fg) + text(L, 108, 40, role, fg), alt)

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
LINKS = ["https://weave.mayank-mobiledev.in", PLAY + "com.rogers.go2homes", "https://dume.mayank-mobiledev.in",
         PLAY + "com.toskie.app", PLAY + "com.amitech.allevents", PLAY + "com.app.intelligere"]


def pic(url, f, width, alt, small=True):
    src = f'<source media="(max-width: 768px)" srcset="{f}-s.svg">' if small else ""
    return f'<a href="{url}"><picture>{src}<img src="{f}.svg" width="{width}" align="top" alt="{alt}"></picture></a>'


GH = "https://github.com/captainrogers69/"
MAIL = re.search(r'mailto:[^"\')\s]+', (ROOT / "README.md").read_text()).group()  # same link the live README has

# ---------- two Windows apps, half width each. Screens are crops of the public store screenshots (sample data) ----------
def window(f, x, y, w, ratio, rx):
    return (f'<clipPath id="w"><rect x="{x}" y="{y}" width="{w}" height="{w * ratio + 40:.1f}" rx="{rx}"/></clipPath><g class="up"><image '
            f'href="data:image/webp;base64,{b64(HERE / f)}" x="{x}" y="{y}" width="{w}" height="{w * ratio:.1f}" clip-path="url(#w)"/></g>')


STORE = "https://apps.microsoft.com/detail/"
WINDOWS = [(STORE + "9nzz5j28gbm2", "idbaba", "IDBABA", "Designed and built for a client", "Built for a client", "#12a594",
            ("Scan the ID.", "The form fills itself."), "idbaba-form.webp", "idbaba-card.webp", 232 / 372),
           (STORE + "9nwg3hcbzvfw", "offerlyiq", "OfferlyIQ", "Co-developer and designer", "Co-developer", "#ff5b3a",
            ("Practise out loud.", "Get a score."), "offerlyiq-score.webp", "offerlyiq-card.webp", 257 / 412)]
for _, f, name, role, short, bg, (l1, l2), wide, tight, ratio in WINDOWS:
    alt = f"{name}. {role}. {l1} {l2} On the Microsoft Store."
    save(f"{f}.svg", 600, 440, bg, text(L, 50, 34, name, INK) + text(L, 80, 23, role, INK) + text(L, 142, 46, l1, INK) + text(L, 190, 46, l2, INK)
         + f'<g transform="translate({576 - R} 0)">{arrow(46, INK, bg)}</g>' + window(wide, L, 214, 552, 458 / 1008, 12), alt)
    save(f"{f}-s.svg", 400, 346, bg, text(L, 60, 48, name, INK) + text(L, 102, 34, short, INK) + window(tight, L, 128, 352, ratio, 14), alt)

CONTACT = [(MAIL, "l-mail", "Email me", "#ffc933"), ("https://linkedin.com/in/mayank-mobiledev", "l-in", "LinkedIn", "#c9b6ff"),
           ("https://x.com/captainroger69", "l-x", "X", "#ffb3d1"), ("https://mayank-mobiledev.in", "l-site", "Website", "#ff5b3a")]
for _, f, label, bg in CONTACT:
    save(f"{f}.svg", 300, 120, bg, text(150, 74, 40, label, INK, "middle"), label)
    save(f"{f}-s.svg", 300, 180, bg, text(150, 110, 58, label, INK, "middle"), label)

ART = ("".join(pic(u, t[0], "33.33%", f"{t[1]}: {t[2]}") for u, t in zip(LINKS, TILES))
       + pic("https://mayank-mobiledev.in", "yadav", "100%", f"Yadav, drawn from {total} contributions in the last year"))
(HERE / "README.md").write_text(f"""# Hi, I'm Mayank, a senior mobile engineer at CodeVIT.

My first name is spelled in apps I've worked on. Tap a letter to open one.

<p>{ART}</p>

I build for phones, Macs and PCs, mostly in Flutter.

<p>{"".join(pic(w[0], w[1], "50%", f"{w[2]}: {w[3]}. On the Microsoft Store.") for w in WINDOWS)}</p>

More on GitHub: [how IDBABA reads an ID]({GH}idgtb-releases), and my forks of [uni_links]({GH}uni_links), [flutter_notification_listener]({GH}flutter_notification_listener) and [web_browser]({GH}web_browser).

<p>{"".join(pic(u, f, "25%", label) for u, f, label, _ in CONTACT)}</p>
""")
print(sum(p.stat().st_size for p in HERE.glob("*.svg") if not p.stem.endswith("-s")) // 1024, "KB desktop")
