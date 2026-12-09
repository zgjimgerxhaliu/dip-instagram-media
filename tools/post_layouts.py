"""Extra DIP post layouts (1080 x 1080), used by render_post.py.

Layouts and their spec fields (all text in Albanian, plain text):

  checklist  A list of things to check, on brand yellow.
             title (under ~45 chars), items (3-4, each under ~40 chars), footer (one line, under ~50)
  bigfact    One big statement on ocean blue, with a short explanation.
             kicker (small label, e.g. "A E DIJE?"), headline (under ~35 chars), body (under ~140), footer (under ~50)
  tip        One practical tip on white, with a yellow number badge.
             label (e.g. "KËSHILLA"), headline (under ~45), body (under ~150), footer (under ~50)
  split      Two side-by-side cards that compare two things (or a myth and the truth).
             title (under ~45), left {label, headline, body}, right {label, headline, body}, footer (under ~50)
             headline under ~20 chars, body under ~70 chars per card.
             For a myth, use left.label "MIT" and right.label "E VËRTETA".
  greeting   Holiday or occasion greeting. kicker (e.g. "GËZUAR"), headline (e.g. "Vitin e Ri"),
             big (e.g. "2027"), body (one warm sentence, under ~110)

No emoji, no exclamation marks in images. Footers usually carry the call to action
("Llogarit dozën, lidhja në bio.").
"""
import html

BLUE, OCEAN, YELLOW, NAVY, WHITE = "#0479f6", "#137dc5", "#f6de04", "#032f89", "#fdfdfd"
E = html.escape


def nb(text):
    for short in (" i ", " e ", " a ", " u ", " të ", " në ", " me ", " në "):
        text = text.replace(short, short[:-1] + " ")
    return text


def logo(src, size):
    return f'<img src="{src}" style="width:{size}px;height:{size}px;display:block;flex:none" alt="">'


def stage(bg, inner, pad="64px 72px", gap=36, justify="center"):
    return (f'<div style="width:1080px;height:1080px;box-sizing:border-box;padding:{pad};background:{bg};'
            f'display:flex;flex-direction:column;justify-content:{justify};gap:{gap}px;'
            f'font-family:Figtree,\'Segoe UI\',system-ui,sans-serif;position:relative;overflow:hidden">{inner}</div>')


def footer(text, color, bg=None):
    if not text:
        return ""
    style = f"background:{bg};padding:14px 28px;border-radius:999px;align-self:flex-start;" if bg else ""
    return f'<p style="margin:0;{style}color:{color};font-size:28px;line-height:34px;font-weight:800">{E(nb(text))}</p>'


def check_icon(color_bg, color_fg):
    return (f'<svg width="56" height="56" viewBox="0 0 56 56" style="flex:none"><circle cx="28" cy="28" r="28" fill="{color_bg}"/>'
            f'<path d="M16 29 L25 37 L41 20" stroke="{color_fg}" stroke-width="7" stroke-linecap="round" '
            f'stroke-linejoin="round" fill="none"/></svg>')


def checklist(spec, logo_src):
    items = "".join(
        f'<div style="display:flex;align-items:center;gap:24px">{check_icon(NAVY, YELLOW)}'
        f'<p style="margin:0;color:{NAVY};font-size:38px;line-height:44px;font-weight:800">{E(nb(i))}</p></div>'
        for i in spec["items"])
    head = (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:32px">'
            f'<h1 style="margin:0;color:{NAVY};font-size:58px;line-height:64px;font-weight:900;max-width:720px">{E(nb(spec["title"]))}</h1>'
            f'<div style="background:{BLUE};border-radius:50%;padding:10px;flex:none">{logo(logo_src, 140)}</div></div>')
    card = (f'<div style="background:{WHITE};border-radius:48px;padding:44px 48px;display:flex;flex-direction:column;gap:26px">'
            f'{items}</div>')
    return stage(YELLOW, head + card + footer(spec.get("footer"), WHITE, NAVY))


def bigfact(spec, logo_src):
    rings = ('<svg width="620" height="620" viewBox="0 0 620 620" style="position:absolute;right:-180px;bottom:-200px" aria-hidden="true">'
             f'<circle cx="310" cy="310" r="300" fill="none" stroke="{BLUE}" stroke-width="40"/>'
             f'<circle cx="310" cy="310" r="190" fill="none" stroke="{BLUE}" stroke-width="40"/>'
             f'<circle cx="310" cy="310" r="80" fill="{YELLOW}"/></svg>')
    inner = (rings +
             f'<div style="display:flex;align-items:center;justify-content:space-between;position:relative">'
             f'<p style="margin:0;background:{YELLOW};color:{NAVY};border-radius:999px;padding:12px 30px;font-size:28px;'
             f'line-height:32px;font-weight:900;letter-spacing:.08em">{E(spec.get("kicker", "A E DIJE?"))}</p>{logo(logo_src, 150)}</div>'
             f'<h1 style="margin:0;color:{YELLOW};font-size:96px;line-height:98px;font-weight:900;position:relative;max-width:900px">{E(nb(spec["headline"]))}</h1>'
             f'<p style="margin:0;color:#ffffff;font-size:38px;line-height:50px;font-weight:700;position:relative;max-width:760px">{E(nb(spec["body"]))}</p>'
             + footer(spec.get("footer"), NAVY, WHITE))
    return stage(OCEAN, inner, gap=40)


def tip(spec, logo_src):
    badge = (f'<div style="position:absolute;right:72px;top:64px">{logo(logo_src, 170)}</div>')
    inner = (badge +
             f'<p style="margin:0;align-self:flex-start;background:{BLUE};color:#fff;border-radius:999px;padding:12px 30px;'
             f'font-size:28px;line-height:32px;font-weight:900;letter-spacing:.08em">{E(spec.get("label", "KËSHILLA"))}</p>'
             f'<h1 style="margin:0;color:{NAVY};font-size:76px;line-height:82px;font-weight:900;max-width:880px">{E(nb(spec["headline"]))}</h1>'
             f'<div style="width:140px;height:12px;border-radius:6px;background:{YELLOW}"></div>'
             f'<p style="margin:0;color:{NAVY};font-size:38px;line-height:52px;font-weight:700;max-width:900px">{E(nb(spec["body"]))}</p>'
             + footer(spec.get("footer"), NAVY, YELLOW))
    return stage(WHITE, inner, pad="80px 72px 72px", gap=36)


def split(spec, logo_src):
    def card(side, bg, fg, label_bg, label_fg, head_color):
        return (f'<div style="flex:1;background:{bg};border-radius:44px;padding:40px 38px;display:flex;flex-direction:column;gap:20px;min-width:0">'
                f'<p style="margin:0;align-self:flex-start;background:{label_bg};color:{label_fg};border-radius:999px;padding:10px 24px;'
                f'font-size:24px;line-height:28px;font-weight:900;letter-spacing:.08em">{E(side["label"])}</p>'
                f'<p style="margin:0;color:{head_color};font-size:52px;line-height:56px;font-weight:900">{E(nb(side["headline"]))}</p>'
                f'<p style="margin:0;color:{fg};font-size:30px;line-height:40px;font-weight:700">{E(nb(side["body"]))}</p></div>')
    head = (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:32px">'
            f'<h1 style="margin:0;color:#fff;font-size:56px;line-height:62px;font-weight:900;max-width:740px">{E(nb(spec["title"]))}</h1>'
            f'{logo(logo_src, 150)}</div>')
    cards = (f'<div style="display:flex;gap:28px;align-items:stretch">'
             + card(spec["left"], OCEAN, "#ffffff", YELLOW, NAVY, "#ffffff")
             + card(spec["right"], WHITE, NAVY, BLUE, "#ffffff", BLUE) + '</div>')
    return stage(BLUE, head + cards + footer(spec.get("footer"), NAVY, YELLOW))


def greeting(spec, logo_src):
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
        for x, y, r, c in ((90, 120, 18, YELLOW), (980, 160, 26, WHITE), (150, 930, 30, WHITE), (940, 900, 20, YELLOW),
                           (860, 80, 10, YELLOW), (60, 560, 12, WHITE), (1020, 560, 14, YELLOW), (300, 70, 9, WHITE)))
    inner = (f'<svg width="1080" height="1080" viewBox="0 0 1080 1080" style="position:absolute;left:0;top:0" aria-hidden="true">{dots}</svg>'
             f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px;position:relative">'
             f'{logo(logo_src, 200)}'
             f'<p style="margin:0;color:{YELLOW};font-size:44px;line-height:48px;font-weight:900;letter-spacing:.3em">{E(spec.get("kicker", "GËZUAR"))}</p>'
             f'<h1 style="margin:0;color:#fff;font-size:88px;line-height:92px;font-weight:900;text-align:center">{E(spec["headline"])}</h1>'
             f'<p style="margin:0;color:{YELLOW};font-size:220px;line-height:200px;font-weight:900;font-style:italic;letter-spacing:-.02em">{E(spec["big"])}</p>'
             f'<p style="margin:0;color:#fff;font-size:34px;line-height:46px;font-weight:700;text-align:center;max-width:820px">{E(nb(spec["body"]))}</p>'
             f'</div>')
    return stage(BLUE, inner, gap=0)


LAYOUTS = {"checklist": checklist, "bigfact": bigfact, "tip": tip, "split": split, "greeting": greeting}


def build_extra(spec, logo_src, font_css):
    body = LAYOUTS[spec["layout"]](spec, logo_src)
    return (f'<!doctype html><html lang="sq"><head><meta charset="utf-8"><style>{font_css}body{{margin:0}}</style>'
            f'</head><body>{body}</body></html>')
