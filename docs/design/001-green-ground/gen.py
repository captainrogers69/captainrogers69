"""Mockup for the profile README, design 001. Writes the SVGs and index.html next to this file.

Reads real screens and fonts from the portfolio repo beside this one. Nothing here is live.
"""
import base64
import json
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SITE = ROOT.parent / "captainrogers69.github.io" / "assets"
data = json.loads((ROOT / "data/contributions.json").read_text())

GREEN, INK, YELLOW, PLUM, ORANGE, BLUE, PAPER = (
    "#39d353", "#0d1117", "#f5c84c", "#2e1322", "#ff7a2e", "#1d4e79", "#f2f3f5")
LEVELS = ["#1c2128", "#0e4429", "#006d32", "#26a641", GREEN]


def b64(path):
    return base64.b64encode(path.read_bytes()).decode()


def img(name, x, y, w, ratio, r=0.09, rot=0, cls="", delay=0):
    """A real screen with rounded corners. ratio = height / width."""
    h, rad = w * ratio, w * r
    cid = f"c{abs(hash((name, x, y)))}"
    turn = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ""
    return (f'<g{turn}><g class="{cls}" style="animation-delay:{delay}s">'
            f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}"/></clipPath>'
            f'<image href="data:image/webp;base64,{b64(SITE / "img/screens" / (name + ".webp"))}" x="{x}" y="{y}" '
            f'width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/></g></g>')


def text(x, y, size, s, fill, medium=True, anchor="start"):
    track = -0.045 if size >= 40 else -0.01
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{500 if medium else 400}" letter-spacing="{size * track:.2f}">{s}</text>')


def lines(x, y, size, rows, fill, lead=1.0, medium=True):
    return "".join(text(x, y + i * size * lead, size, r, fill, medium) for i, r in enumerate(rows))


def pill(x, y, s, bg, fg, size=22):
    w = len(s) * size * 0.53 + size * 2
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size * 2.3:.0f}" rx="{size * 1.15}" fill="{bg}"/>'
            + text(x + w / 2, y + size * 1.5, size, s, fg, anchor="middle"))


def save(name, w, h, bg, body, label):
    (HERE / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<style>
@font-face{{font-family:G;font-weight:500;src:url(data:font/woff2;base64,{b64(SITE / "fonts/Geist-Medium.woff2")})}}
@font-face{{font-family:G;font-weight:400;src:url(data:font/woff2;base64,{b64(SITE / "fonts/Geist-Regular.woff2")})}}
text{{font-family:G,system-ui,sans-serif}}
@media (prefers-reduced-motion:no-preference){{
.rise{{animation:rise .9s cubic-bezier(.16,1,.3,1) backwards}}
.drop{{animation:drop .9s cubic-bezier(.16,1,.3,1) backwards}}
.fill{{animation:fill .5s cubic-bezier(.16,1,.3,1) backwards}}}}
@keyframes rise{{from{{transform:translateY(48px)}}}}
@keyframes drop{{from{{transform:translateY(-28px)}}}}
@keyframes fill{{from{{opacity:.6}}}}
</style>
<rect width="{w}" height="{h}" fill="{bg}"/>
{body}
</svg>''')


def grid(x, y, step, cell, weeks):
    days = data["days"]
    first = date.fromisoformat(days[0]["date"])
    sunday = first.toordinal() - (first.weekday() + 1) % 7
    pos = [(divmod(date.fromisoformat(d["date"]).toordinal() - sunday, 7), d["level"]) for d in days]
    skip = max(c for (c, _), _ in pos) + 1 - weeks
    return "".join(
        f'<rect class="fill" style="animation-delay:{(c - skip) * .012:.2f}s" x="{x + (c - skip) * step:.1f}" '
        f'y="{y + r * step:.1f}" width="{cell}" height="{cell}" rx="{cell * .2:.1f}" fill="{LEVELS[min(lv, 4)]}"/>'
        for (c, r), lv in pos if c >= skip)


def ascii_art(x, y, scale):
    src = (ROOT / "ascii.svg").read_text()
    rows = re.search(r'<g class="a"[^>]*>(.*?)</g>', src, re.S).group(1)
    rows = re.sub(r' style="[^"]*"', "", rows)
    return (f'<g transform="translate({x} {y}) scale({scale}) translate(-16 -46)" xml:space="preserve" fill="{GREEN}" '
            f'font-size="6.68">' + rows.replace("<text ", '<text style="font-family:ui-monospace,Menlo,Consolas,monospace;white-space:pre" ') + "</g>")


total = f'{data["stats"]["total"]:,}'
best_run = data["stats"]["longest_streak"]
PHONE = 995 / 441

# ---------- wide, 1000 units ----------
M = 44
apps = [("intelligere2-1", 995 / 441), ("go2home-1", 975 / 547), ("ae1-1", 979 / 443), ("toskie-nearby", 834 / 443), ("weave-phone-up-next", 1428 / 700)]
tops = [580, 548, 510, 466, 292]
widths = [160, 160, 160, 160, 201]
gap = 17.5
save("hero.svg", 1000, 700, GREEN,
     lines(M - 6, 158, 148, ["Mayank Yadav", "ships apps."], INK, .94)
     + lines(M, 372, 27, ["Senior Mobile Engineer at CodeVIT.", "I build Flutter apps for phones and Macs."], INK, 1.35, False)
     + "".join(img(n, M + i * (160 + gap), tops[i], widths[i], r, cls="rise", delay=.1 + i * .08) for i, (n, r) in enumerate(apps)),
     "Mayank Yadav ships apps. Senior Mobile Engineer at CodeVIT.")
save("year.svg", 1000, 330, INK,
     grid(M, 20, 17.27, 14, 53)
     + text(M - 3, 232, 72, f"{total} contributions in a year.", "#fff")
     + text(M, 284, 25, f"Longest run, {best_run} days. This graph redraws itself every morning.", "#a9b1bb", False),
     f"{total} contributions in a year")
save("weave.svg", 1000, 560, YELLOW,
     f'<path d="M600 0H1000V400A400 400 0 0 1 600 0Z" fill="#141414"/>'
     + lines(M - 4, 130, 77, ["Remember less.", "Do more."], INK, 1)
     + lines(M, 272, 25, ["Weave is my to-do app. It works offline,", "rings on the minute and syncs", "phone, Mac and PC."], INK, 1.35, False)
     + pill(M, 388, "Get Weave", INK, "#fff")
     + img("weave-mac-up-next", 530, 270, 600, .625, .02, cls="rise")
     + img("weave-phone-list", 748, 90, 208, 1428 / 700, .1, 3, "rise", .12),
     "Weave: remember less, do more. My to-do app for phone, Mac and PC.")
save("dume.svg", 1000, 470, PLUM,
     '<rect x="150" y="-30" width="700" height="60" fill="#000"/>'
     + img("dume-music", 150, 0, 700, 585 / 2066, .03, cls="drop")
     + text(M - 4, 316, 80, "DUM-E lives in your notch.", "#fff")
     + lines(M, 368, 25, ["My next one, for the Mac. It tells you what’s coming, keeps what you copy,", "then goes back to being a notch. Nearly ready."], "#f0d9cf", 1.35, False)
     + "", "DUM-E lives in your Mac's notch. Nearly ready.")
save("allevents.svg", 1000, 500, BLUE,
     text(M - 12, 226, 262, "450k", "#fff")
     + text(M - 2, 310, 54, "downloads for AllEvents.", "#fff")
     + lines(M, 366, 25, ["Passed while I was on the team, 2023 to 2024.", "I led the search that made finding events", "35% more efficient."], "#d5e6f4", 1.35, False)
     + img("ae1-4", 640, 150, 190, 979 / 443, .1, -4, "rise")
     + img("ae1-1", 782, 60, 210, 979 / 443, .1, 4, "rise", .1),
     "AllEvents passed 450k downloads while I was on the team")
for f, n, bg, fg, shot, ratio, what in [
        ("toskie", "Toskie", "#e4d3f0", INK, "toskie-nearby", 834 / 443, ["Jobs, courses and", "people near you"]),
        ("go2homes", "Go2Homes", "#6c3a97", "#fff", "go2home-4", 975 / 547, ["Homes to rent or buy,", "with video tours"]),
        ("intelligere", "Intelligere", "#cfe0ee", INK, "intelligere2-2", 995 / 441, ["Free invoicing for", "any business"])]:
    save(f"{f}.svg", 400, 520, bg,
         text(26, 74, 58, n, fg) + lines(28, 116, 26, what, fg, 1.25, False) + img(shot, 80, 190, 240, ratio, .09, cls="rise"),
         f"{n}: {' '.join(what)}")
save("hello.svg", 1000, 460, INK,
     lines(M - 5, 130, 104, ["Let’s build", "something."], GREEN, .96)
     + lines(M, 296, 25, ["Five years, six teams. Flutter, Node.js", "and TypeScript. Open to freelance work."], "#fff", 1.35, False)
     + pill(M, 366, "Email me", GREEN, INK)
     + ascii_art(560, 26, 1.24), "Let's build something. Email me.")
for f, s, bg, fg in [("l-site", "Portfolio", GREEN, INK), ("l-in", "LinkedIn", PAPER, INK), ("l-x", "X", PAPER, INK), ("l-term", "Terminal", GREEN, INK)]:
    save(f"{f}.svg", 250, 110, bg, text(125, 68, 42, s, fg, anchor="middle"), s)

# ---------- phone, 400 units ----------
m = 22
save("hero-s.svg", 400, 560, GREEN,
     lines(m - 3, 84, 82, ["Mayank", "Yadav", "ships", "apps."], INK, .9)
     + lines(m, 348, 18, ["Senior Mobile Engineer", "at CodeVIT. Flutter apps", "for phones and Macs."], INK, 1.3, False)
     + "".join(img(n, x, y, 112, r, cls="rise", delay=d) for n, r, x, y, d in [
         (*apps[2], 22, 450, .1), (*apps[3], 144, 410, .18), (*apps[4], 266, 330, .26)]),
     "Mayank Yadav ships apps. Senior Mobile Engineer at CodeVIT.")
save("year-s.svg", 400, 300, INK,
     grid(m, 14, 13.7, 11, 26) + lines(m - 2, 164, 46, [total, "contributions"], "#fff", 1)
     + lines(m, 244, 18, [f"in a year. Longest run, {best_run} days.", "Redrawn every morning."], "#a9b1bb", 1.3, False),
     f"{total} contributions in a year")
save("weave-s.svg", 400, 590, YELLOW,
     f'<path d="M268 0H400V132A132 132 0 0 1 268 0Z" fill="#141414"/>'
     + lines(m - 2, 158, 62, ["Remember", "less.", "Do more."], INK, .96)
     + lines(m, 312, 18, ["Weave is my to-do app. It works", "offline, rings on the minute and", "syncs phone, Mac and PC."], INK, 1.3, False)
     + pill(m, 382, "Get Weave", INK, "#fff", 18)
     + img("weave-phone-list", 226, 372, 152, 1428 / 700, .1, 3, "rise"), "Weave, my to-do app")
save("dume-s.svg", 400, 330, PLUM,
     img("dume-music", 14, 0, 372, 585 / 2066, .03, cls="drop") + lines(m - 2, 176, 54, ["DUM-E lives", "in your notch."], "#fff", .98)
     + lines(m, 264, 18, ["My next one, for the Mac.", "Nearly ready."], "#f0d9cf", 1.3, False), "DUM-E, a Mac app. Nearly ready.")
save("allevents-s.svg", 400, 520, BLUE,
     text(m - 7, 130, 150, "450k", "#fff") + lines(m - 1, 180, 32, ["downloads for AllEvents."], "#fff", 1)
     + lines(m, 226, 18, ["Passed while I was on the team. I led the", "search that made finding events 35%", "more efficient."], "#d5e6f4", 1.3, False)
     + img("ae1-4", 62, 324, 136, 979 / 443, .1, -4, "rise") + img("ae1-1", 200, 306, 146, 979 / 443, .1, 4, "rise", .1),
     "AllEvents passed 450k downloads")
save("hello-s.svg", 400, 560, INK,
     lines(m - 2, 74, 62, ["Let’s build", "something."], GREEN, .96)
     + lines(m, 172, 18, ["Five years, six teams.", "Open to freelance work."], "#fff", 1.3, False)
     + pill(m, 212, "Email me", GREEN, INK, 18) + ascii_art(56, 274, .85), "Let's build something. Email me.")

# ---------- README lookalike ----------
band = lambda n: (f'<a href="#"><picture><source media="(max-width: 768px)" srcset="{n}-s.svg">'
                  f'<img src="{n}.svg" width="100%" align="top"></picture></a>')
cell = lambda n, w: f'<a href="#"><img src="{n}.svg" width="{w}" align="top"></a>'
body = ("".join(band(n) for n in ("hero", "year", "weave", "dume", "allevents"))
        + "".join(cell(n, "33.33%") for n in ("toskie", "go2homes", "intelligere")) + band("hello")
        + "".join(cell(n, "25%") for n in ("l-site", "l-in", "l-x", "l-term")))
(HERE / "index.html").write_text(f'''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>README design 001</title>
<style>body{{margin:0;background:#fff;color:#1f2328;font:16px/1.5 -apple-system,sans-serif}}
main{{max-width:846px;margin:24px auto;padding:24px;border:1px solid #d1d9e0;border-radius:6px}}
p{{margin:0}}img{{max-width:100%;box-sizing:content-box}}
@media(prefers-color-scheme:dark){{body{{background:#0d1117}}main{{border-color:#3d444d}}}}
@media(max-width:768px){{main{{margin:16px;padding:16px}}}}</style><main><p>{body}</p></main>''')
print("ok", sum(p.stat().st_size for p in HERE.glob("*.svg")) // 1024, "KB")
