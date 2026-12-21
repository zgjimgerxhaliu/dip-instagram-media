"""Vertical versions (1080 x 1920) of the post templates, so videos and Stories do not all share the Q&A look.
No tagline anywhere: uses tools/logo-disc-plain.png (the DIP disc without "And just swim.").

Usage:
    python3 tools/render_video.py spec.json tiktok/<file-name>.mp4      15 s video
    python3 tools/render_video.py spec.json stories/<file-name>.png     Story image (layouts snowtip, storytip)

Layouts and spec fields (Albanian text; the hook always fills the screen for the first 2.6 s):
  tip      white. label, hook, answer, body, fix, footer; optional "art": "tiles" (limescale line that clears; default: water waves)
  checklist yellow, white card. hook, title, items (3-4, under ~28 chars each), footer
  split    yellow, two stacked cards. hook, title, left/right {label, headline, body, days}, footer
  bigfact  ocean blue with rings. label1, hook, label2, answer, body, tip [3 lines]
  scenes   full-screen colour scenes: "scenes" exactly as in render_reel_scenes.py
  snowtip  Story image on navy with snow and a covered pool (winter only). label, headline, body
  storytip Story image. "look": "white" | "yellow" | "ocean"; label, headline, body
Every video ends on a logo card; "end_bg" sets its colour. Text stays inside x 90-950, y 260-1500.
"""
import html
import json
import os
import random
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_reel_scenes as rs  # noqa: E402
from render_post import font_faces  # noqa: E402

BLUE, OCEAN, YELLOW, NAVY, WHITE = "#0479f6", "#137dc5", "#f6de04", "#032f89", "#fdfdfd"
LOGO = f"file://{HERE}/logo-disc-plain.png"


def T(s):
    return html.escape(rs.nb(s))


def pill(text, bg, fg, at, size=40):
    return (f'<p style="margin:0 0 36px;align-self:flex-start;background:{bg};color:{fg};border-radius:999px;padding:16px 38px;'
            f'font-size:{size}px;line-height:{size + 6}px;font-weight:900;letter-spacing:.07em;'
            f'animation:pop .4s cubic-bezier(.2,1.4,.4,1) {at}s both">{T(text)}</p>')


def p(text, size, colour, at, weight=900, mb=30, lh=1.08):
    return (f'<p class="ln" style="margin:0 0 {mb}px;font-size:{size}px;line-height:{int(size * lh)}px;color:{colour};'
            f'font-weight:{weight};animation:up .4s ease-out {at}s both">{T(text)}</p>')


def corner(at, ring=""):
    return f'<img src="{LOGO}" style="position:absolute;left:90px;top:130px;width:130px;border-radius:50%;{ring}animation:pop .4s ease-out {at}s both">'


def end(spec, at=12.6):
    bg = spec.get("end_bg", BLUE)
    fg = WHITE if bg in rs.DARK else NAVY
    ring = f"box-shadow:0 0 0 26px {BLUE};" if bg == YELLOW else ""
    raw = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:48px">'
           f'<img src="{LOGO}" style="width:460px;border-radius:50%;{ring}animation:pop .5s cubic-bezier(.2,1.4,.4,1) {at + .1}s both">'
           f'<p style="margin:0;text-align:center;font-size:54px;line-height:64px;font-weight:900;color:{fg};'
           f'animation:up .4s ease-out {at + .4}s both">Kimikate për pishina private<br>në Kosovë</p></div>')
    return {"at": at, "bg": bg, "raw": raw}


def tiles(at, clear=None):
    """Blue pool tiles with a white limescale line; the line clears at `clear`."""
    g = "".join(f'<rect x="{x * 180 + 5}" y="{y * 140 + 5}" width="170" height="130" rx="14" fill="{c}"/>'
                for y in range(3) for x, c in enumerate([OCEAN, BLUE, OCEAN, BLUE, OCEAN, BLUE] if y % 2 else [BLUE, OCEAN, BLUE, OCEAN, BLUE, OCEAN]))
    fade = f"animation:wipe 1.6s ease-in-out {clear}s both" if clear else ""
    rnd = random.Random(3)
    top = [(x, 128 + rnd.randint(-12, 12)) for x in range(0, 1081, 60)]
    low = [(x, 205 + rnd.choice([-16, -6, 4, 14, 34])) for x in range(1080, -1, -60)]

    def curve(pts):
        return "".join(f"Q{x0} {y0} {(x0 + x1) / 2} {(y0 + y1) / 2} " for (x0, y0), (x1, y1) in zip(pts, pts[1:])) + f"L{pts[-1][0]} {pts[-1][1]} "
    crust = (f'<g style="{fade}"><path d="M0 {top[0][1]} {curve(top)}L1080 {low[0][1]} {curve(low)}Z" fill="#fff" stroke="#dfe7ee" stroke-width="5"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe7ee"/>' for x, y, r in
                       ((120, 160, 10), (260, 180, 7), (410, 150, 12), (560, 176, 8), (700, 158, 11), (860, 180, 7), (980, 152, 9))) + '</g>')
    return (f'<svg width="1080" height="425" viewBox="0 0 1080 425" style="position:absolute;left:0;bottom:0;'
            f'animation:in .4s ease-out {at}s both">{g}{crust}</svg>')


def waves(at, clear=None):
    w = "".join(f'<path d="M-60 {y} ' + "".join(f"q75 {-46 if i % 2 else 46} 150 0 " for i in range(8)) + f'V425 H-60Z" fill="{c}"/>'
                for y, c in ((90, YELLOW), (150, OCEAN), (220, BLUE)))
    return (f'<svg width="1080" height="425" viewBox="0 0 1080 425" style="position:absolute;left:0;bottom:0;animation:in .4s ease-out {at}s both">{w}</svg>')


def checklist(s):
    a = corner(0, f"box-shadow:0 0 0 10px {BLUE};") + p(s["hook"], 150, NAVY, .15)
    n = len(s["items"])
    step = 6.0 / n
    tick = (f'<svg width="84" height="84" viewBox="0 0 56 56" style="flex:none"><circle cx="28" cy="28" r="28" fill="{NAVY}"/>'
            f'<path d="M16 29 L25 37 L41 20" stroke="{YELLOW}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')
    rows = "".join(f'<div style="display:flex;align-items:center;gap:32px;animation:up .4s ease-out {3.1 + i * step:.2f}s both">{tick}'
                   f'<p style="margin:0;font-size:58px;line-height:66px;font-weight:900;color:{NAVY}">{T(t)}</p></div>' for i, t in enumerate(s["items"]))
    b = (corner(2.6, f"box-shadow:0 0 0 10px {BLUE};") + p(s["title"], 92, NAVY, 2.65, mb=44) +
         f'<div style="width:900px;background:{WHITE};border-radius:52px;padding:54px 48px;display:flex;flex-direction:column;gap:44px;'
         f'animation:up .4s ease-out 2.8s both">{rows}</div>' +
         f'<p style="margin:44px 0 0;align-self:flex-start;background:{NAVY};color:#fff;border-radius:36px;padding:26px 40px;font-size:54px;'
         f'line-height:62px;font-weight:900;animation:pop .4s cubic-bezier(.2,1.4,.4,1) 9.8s both">{T(s["footer"])}</p>')
    return {"pops": [round(3.1 + i * step, 2) for i in range(n)] + [9.8], "scenes": [{"at": 0, "bg": YELLOW, "raw": a}, {"at": 2.6, "bg": YELLOW, "raw": b}]}


def storytip(s):
    bg, head, fg, pb, pf, ring = {"white": (WHITE, NAVY, NAVY, BLUE, WHITE, ""),
                                  "yellow": (YELLOW, NAVY, NAVY, NAVY, YELLOW, f"box-shadow:0 0 0 12px {BLUE};"),
                                  "ocean": (OCEAN, YELLOW, WHITE, YELLOW, NAVY, "")}[s.get("look", "white")]
    if s.get("look") == "ocean":
        art = (f'<svg width="1100" height="1100" viewBox="0 0 620 620" style="position:absolute;right:-480px;bottom:-420px">'
               f'<circle cx="310" cy="310" r="290" fill="none" stroke="{BLUE}" stroke-width="36"/><circle cx="310" cy="310" r="190" fill="none" '
               f'stroke="{BLUE}" stroke-width="36"/><circle cx="310" cy="310" r="92" fill="{YELLOW}"/></svg>')
    else:
        art = waves(0).replace("animation:in .4s ease-out 0s both", "")
        if s.get("look") == "yellow":
            art = art.replace(f'fill="{YELLOW}"', f'fill="{WHITE}"')
    return (f'<!doctype html><html lang="sq"><head><meta charset="utf-8"><style>{font_faces()}body{{margin:0}}</style></head><body>'
            f'<div class="stage" style="position:relative;width:1080px;height:1920px;overflow:hidden;background:{bg};font-family:Figtree">{art}'
            f'<div id="c" style="position:absolute;left:72px;right:72px;top:270px;display:flex;flex-direction:column;align-items:flex-start;gap:56px">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;width:100%"><p style="margin:0;background:{pb};color:{pf};'
            f'border-radius:999px;padding:18px 40px;font-size:40px;line-height:44px;font-weight:900;letter-spacing:.07em">{T(s["label"])}</p>'
            f'<img src="{LOGO}" style="width:150px;border-radius:50%;{ring}"></div>'
            f'<h1 style="margin:0;color:{head};font-size:132px;line-height:140px;font-weight:900">{T(s["headline"])}</h1>'
            f'<p style="margin:0;color:{fg};font-size:62px;line-height:78px;font-weight:800">{T(s["body"])}</p></div></div></body></html>')


def tip(s):
    tiles = globals()["tiles"] if s.get("art") == "tiles" else waves
    a = (corner(0) + pill(s["label"], BLUE, WHITE, .05) + p(s["hook"], 148, NAVY, .15) + tiles(0))
    b = (corner(2.6) + p(s["answer"], 132, BLUE, 2.7) +
         f'<div style="width:170px;height:16px;border-radius:8px;background:{YELLOW};margin:6px 0 44px;animation:up .3s ease-out 3.1s both"></div>' +
         p(s["body"], 72, NAVY, 3.6, 800, 0, 1.2) + tiles(2.6))
    c = (corner(7.6) + p(s["fix"], 116, NAVY, 7.7, mb=44) +
         f'<p style="margin:0;align-self:flex-start;background:{YELLOW};color:{NAVY};border-radius:36px;padding:28px 40px;font-size:60px;'
         f'line-height:70px;font-weight:900;animation:pop .4s cubic-bezier(.2,1.4,.4,1) 9.8s both">{T(s["footer"])}</p>' + tiles(7.6, 8.2))
    css = "@keyframes wipe{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(0 0 0 100%)}}"
    return {"css": css, "pops": [3.6, 9.8], "scenes": [{"at": t, "bg": WHITE, "raw": r} for t, r in ((0, a), (2.6, b), (7.6, c))]}


def split(s):
    def card(d, bg, label_bg, label_fg, head, fg, at):
        days = ""
        if d.get("days"):
            days = '<div style="display:flex;gap:16px;margin-top:30px">' + "".join(
                f'<div style="width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:44px;'
                f'font-weight:900;background:{YELLOW if n in d["days"] else "rgba(255,255,255,.16)"};color:{NAVY if n in d["days"] else WHITE};'
                f'animation:pop .35s cubic-bezier(.2,1.4,.4,1) {at + .7 + i * .12}s both">{n}</div>'
                for i, n in enumerate(["H", "Ma", "Më", "E", "P", "Sh", "D"])) + '</div>'
        return (f'<div style="width:900px;background:{bg};border-radius:52px;padding:46px 50px 50px;margin-bottom:34px;'
                f'display:flex;flex-direction:column;animation:up .45s ease-out {at}s both">'
                f'<p style="margin:0 0 20px;align-self:flex-start;background:{label_bg};color:{label_fg};border-radius:999px;padding:12px 32px;'
                f'font-size:38px;line-height:42px;font-weight:900;letter-spacing:.07em">{T(d["label"])}</p>'
                f'<p style="margin:0;font-size:104px;line-height:110px;font-weight:900;color:{head};white-space:nowrap">{T(d["headline"])}</p>'
                f'<p style="margin:14px 0 0;font-size:54px;line-height:64px;font-weight:800;color:{fg}">{T(d["body"])}</p>{days}</div>')
    drop = (f'<svg width="560" height="560" viewBox="0 0 96 96" style="position:absolute;right:-60px;bottom:200px;rotate:12deg;'
            f'animation:pop .6s cubic-bezier(.2,1.4,.4,1) .7s both"><path d="M34 16H62M40 16V68a8 8 0 0 0 16 0V16" stroke="{NAVY}" stroke-width="6" '
            f'stroke-linecap="round" fill="{WHITE}"/><path d="M43 44H53V68a5 5 0 0 1-10 0Z" fill="{BLUE}"/></svg>')
    a = corner(0, f"box-shadow:0 0 0 10px {BLUE};") + p(s["hook"], 158, NAVY, .15) + drop
    b = (corner(2.6, f"box-shadow:0 0 0 10px {BLUE};") + p(s["title"], 88, NAVY, 2.65, mb=40) +
         card(s["left"], NAVY, YELLOW, NAVY, WHITE, WHITE, 2.9) + card(s["right"], WHITE, BLUE, WHITE, BLUE, NAVY, 6.4) +
         f'<p style="margin:6px 0 0;font-size:58px;line-height:66px;font-weight:900;color:{NAVY};animation:up .4s ease-out 9.6s both">{T(s["footer"])}</p>')
    return {"pops": [2.9, 6.4, 9.6], "scenes": [{"at": 0, "bg": YELLOW, "raw": a}, {"at": 2.6, "bg": YELLOW, "raw": b}]}


def bigfact(s):
    def rings(i):
        return (f'<svg width="1300" height="1300" viewBox="0 0 620 620" style="position:absolute;right:-560px;bottom:-470px;animation:grow 15s linear 0s both">'
                f'<circle cx="310" cy="310" r="290" fill="none" stroke="{BLUE}" stroke-width="36"/><circle cx="310" cy="310" r="190" fill="none" '
                f'stroke="{BLUE}" stroke-width="36"/><circle cx="310" cy="310" r="92" fill="{YELLOW}"/></svg>')
    def wrap(x):
        return f'<div style="position:relative;display:flex;flex-direction:column">{x}</div>'
    a = rings(0) + corner(0) + wrap(pill(s["label1"], YELLOW, NAVY, .05, 48) + p(s["hook"], 134, WHITE, .15))
    b = rings(1) + corner(2.6) + wrap(pill(s["label2"], WHITE, BLUE, 2.65, 48) + p(s["answer"], 176, YELLOW, 2.75, mb=44) + p(s["body"], 74, WHITE, 3.8, 800, 0, 1.2))
    t = s["tip"]
    c = rings(2) + corner(8.2) + wrap(p(t[0], 112, WHITE, 8.3, mb=44) + p(t[1], 132, YELLOW, 9.2, mb=44) + p(t[2], 74, WHITE, 10.2, 800))
    return {"css": "@keyframes grow{from{scale:1}to{scale:1.12}}", "pops": [3.8, 9.2, 10.2],
            "scenes": [{"at": t0, "bg": OCEAN, "raw": r} for t0, r in ((0, a), (2.6, b), (8.2, c))]}


def snowtip(s):
    rnd = random.Random(4)
    spots = [(rnd.randint(0, 1080), rnd.randint(0, 1920)) for _ in range(140)]
    spots = [(x, y) for x, y in spots if not (50 < x < 1030 and (250 < y < 800 or 1180 < y < 1600))]   # keep text clear
    snow = "".join(f'<circle cx="{x}" cy="{y}" r="{rnd.choice([4, 5, 7, 10])}" fill="#fff" opacity="{rnd.choice([.25, .4, .6])}"/>' for x, y in spots)
    pool = (f'<svg width="936" height="400" viewBox="0 0 936 400">'
            f'<rect x="0" y="150" width="936" height="250" rx="40" fill="{WHITE}"/><path d="M96 150H840V318Q840 350 808 350H128Q96 350 96 318Z" fill="{BLUE}"/>'
            f'<path d="M60 140 Q468 260 876 140 L876 166 Q468 292 60 166Z" fill="{YELLOW}"/>'
            f'<path d="M52 142 Q70 78 150 92 Q200 40 290 92 Q360 60 430 118 Q520 64 600 104 Q680 44 760 92 Q860 74 884 142 Q468 262 52 142Z" fill="#e9f2fd"/></svg>')
    return (f'<!doctype html><html lang="sq"><head><meta charset="utf-8"><style>{font_faces()}body{{margin:0}}</style></head><body>'
            f'<div class="stage" style="position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 45%,#0a4bb8,{NAVY} 75%);font-family:Figtree">'
            f'<svg width="1080" height="1920" style="position:absolute;inset:0">{snow}</svg>'
            f'<div id="c" style="position:absolute;left:72px;right:72px;top:270px;display:flex;flex-direction:column;align-items:flex-start;gap:38px">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;width:100%"><p style="margin:0;background:{YELLOW};color:{NAVY};'
            f'border-radius:999px;padding:18px 40px;font-size:40px;line-height:44px;font-weight:900;letter-spacing:.07em">{T(s["label"])}</p>'
            f'<img src="{LOGO}" style="width:150px"></div>'
            f'<h1 style="margin:0;color:{YELLOW};font-size:118px;line-height:126px;font-weight:900">{T(s["headline"])}</h1>{pool}'
            f'<p style="margin:0;color:#fff;font-size:54px;line-height:68px;font-weight:800">{T(s["body"])}</p></div></div></body></html>')


def main():
    spec, out = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
    lay = spec["layout"]
    if lay in ("snowtip", "storytip"):
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as t:
            t.write({"snowtip": snowtip, "storytip": storytip}[lay](spec))
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch(executable_path=os.environ.get("CHROME_PATH", "/usr/bin/google-chrome"))
            pg = br.new_page(viewport={"width": 1080, "height": 1920})
            pg.goto("file://" + t.name)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(400)
            b = pg.evaluate("document.querySelector('#c').getBoundingClientRect().bottom")
            pg.screenshot(path=out)
            br.close()
        print(f"rendered {out}; bottom {b:.0f}px ({'OK' if b <= 1580 else 'TOO TALL'})")
        return
    full = {"scenes": list(spec["scenes"])} if lay == "scenes" else {"tip": tip, "checklist": checklist, "split": split, "bigfact": bigfact}[lay](spec)
    full["scenes"].append(end(spec))
    if spec.get("music"):
        full["music"] = spec["music"]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as t:
        json.dump(full, t, ensure_ascii=False)
    sys.argv = [sys.argv[0], t.name, out]
    rs.main()


if __name__ == "__main__":
    main()
