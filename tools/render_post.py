"""Render a DIP Instagram post (1080 x 1080 PNG) from a JSON spec.

Usage:
    python3 tools/render_post.py spec.json posts/<file-name>.png

Spec fields (all text in Albanian, plain text, no HTML):
    layout:   "qa" | "myth" | "steps", or one of the extra layouts in tools/post_layouts.py
              ("checklist", "bigfact", "tip", "split", "greeting"; read its docstring for their fields)
    question: text in the dark question bubble
              (for "myth": the myth statement)
    answer:   big headline in the white answer bubble
              (qa: "Po." / "7,2 deri 7,6."; myth: "Është e kundërta."; steps: "3 hapa, pa panik.")
    body:     one or two sentences under the answer (qa, myth)
    steps:    list of 2-4 short steps (steps layout only)
    tip:      list of exactly 3 short lines; the second line is drawn in brand yellow

Needs: python3 with playwright, and a Chrome/Chromium binary
(set CHROME_PATH, default /usr/bin/google-chrome; or run `playwright install chromium`).
Brand rules: https://claude.ai/artifact/N3h8aj3yoPrqgaV5YJq5oG (DIP design system README).
"""
import html
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, OCEAN, YELLOW, NAVY, WHITE = "#0479f6", "#137dc5", "#f6de04", "#032f89", "#fdfdfd"

E = html.escape


def font_faces():
    return "".join(
        f"@font-face{{font-family:Figtree;font-weight:{w};"
        f"src:url(file://{HERE}/fonts/figtree-latin-{w}-normal.woff2)}}"
        for w in (700, 800, 900)
    )


PLUS = (f'<svg width="88" height="88" viewBox="0 0 88 88" style="flex:none"><path d="M44 12V76M12 44H76" '
        f'stroke="{YELLOW}" stroke-width="18" stroke-linecap="round" fill="none"/></svg>')
MINUS = (f'<svg width="88" height="88" viewBox="0 0 88 88" style="flex:none"><path d="M12 44H76" '
         f'stroke="{BLUE}" stroke-width="18" stroke-linecap="round" fill="none"/></svg>')
TUBE = ('<svg width="96" height="96" viewBox="0 0 96 96" style="flex:none"><circle cx="48" cy="48" r="44" '
        'stroke="#ffffff" stroke-width="5" fill="none"/><path d="M38 24H58M42 24V64a6 6 0 0 0 12 0V24M42 46H54" '
        'stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')


def pill(word, bg, fg, width, size):
    return (f'<p style="margin:0;flex:none;width:{width}px;text-align:center;background:{bg};color:{fg};'
            f'border-radius:999px;padding:12px 0;font-size:{size}px;line-height:32px;font-weight:900;'
            f'letter-spacing:0.06em">{E(word)}</p>')


def keep_short_words(text):
    # Keep one-letter Albanian words (i, e, a, u, ...) on the same line as the next word.
    s = text
    for short in (" i ", " e ", " a ", " u ", " të ", " në "):
        s = s.replace(short, short[:-1] + " ")
    return s


def build(spec):
    layout = spec["layout"]
    q_label = pill("MIT", YELLOW, NAVY, 150, 28) if layout == "myth" else PLUS
    a_label = pill("E VËRTETA", BLUE, "#ffffff", 190, 24) if layout == "myth" else MINUS
    question = E(keep_short_words(spec["question"]))
    answer = E(spec["answer"])
    if layout == "steps":
        rows = "".join(
            f'<div style="display:flex;align-items:center;gap:20px">'
            f'<p style="margin:0;flex:none;width:52px;height:52px;border-radius:50%;background:{YELLOW};color:{NAVY};'
            f'font-size:28px;line-height:52px;text-align:center;font-weight:900">{i}</p>'
            f'<p style="margin:0;color:{NAVY};font-size:30px;line-height:36px;font-weight:700">{E(keep_short_words(s))}</p></div>'
            for i, s in enumerate(spec["steps"], 1))
        inner = (f'<div style="display:flex;flex-direction:column;gap:14px">'
                 f'<p style="margin:0;color:{BLUE};font-size:52px;line-height:56px;font-weight:900">{answer}</p>{rows}</div>')
        logo = 180
    else:
        inner = (f'<div style="display:flex;flex-direction:column;gap:8px">'
                 f'<p style="margin:0;color:{BLUE};font-size:{56 if len(spec["answer"]) > 12 else 64}px;line-height:68px;font-weight:900">{answer}</p>'
                 f'<p style="margin:0;color:{NAVY};font-size:30px;line-height:38px;font-weight:700">{E(keep_short_words(spec["body"]))}</p></div>')
        logo = 220
    t1, t2, t3 = (E(x) for x in spec["tip"])
    return f"""<!doctype html><html lang="sq"><head><meta charset="utf-8"><style>{font_faces()}body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1080px;box-sizing:border-box;padding:48px 64px;background:{BLUE};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;font-family:Figtree,sans-serif">
<img src="file://{HERE}/logo.png" style="width:{logo}px;height:{round(logo*1.0236)}px;display:block">
<div style="position:relative;width:100%;box-sizing:border-box;background:{OCEAN};border-radius:48px;padding:34px 48px;display:flex;align-items:center;gap:36px">
{q_label}<div style="width:3px;align-self:stretch;background:{YELLOW};flex:none"></div>
<h1 style="margin:0;color:#ffffff;font-size:44px;line-height:52px;font-weight:800">{question}</h1>
<div style="position:absolute;left:56px;bottom:-26px;width:52px;height:28px;background:{OCEAN};clip-path:polygon(0 0,100% 0,0 100%)"></div></div>
<div style="position:relative;width:100%;box-sizing:border-box;background:{WHITE};border-radius:48px;padding:32px 48px;display:flex;align-items:center;gap:36px">
{a_label}<div style="width:3px;align-self:stretch;background:{BLUE};flex:none"></div>{inner}
<div style="position:absolute;right:64px;bottom:-26px;width:52px;height:28px;background:{WHITE};clip-path:polygon(0 0,100% 0,100% 100%)"></div></div>
<div style="display:flex;align-items:center;gap:28px;margin-top:12px">{TUBE}<div style="width:3px;height:96px;background:#ffffff;flex:none"></div>
<div style="display:flex;flex-direction:column;gap:2px;font-size:28px;line-height:34px;font-weight:700">
<p style="margin:0;color:#ffffff">{t1}</p><p style="margin:0;color:{YELLOW}">{t2}</p><p style="margin:0;color:#ffffff">{t3}</p></div></div>
</div></body></html>"""


def main():
    spec_path, out_path = sys.argv[1], sys.argv[2]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    if spec["layout"] in ("qa", "myth", "steps"):
        page_html = build(spec)
    else:
        sys.path.insert(0, HERE)
        from post_layouts import build_extra
        page_html = build_extra(spec, f"file://{HERE}/logo-disc.png", font_faces())
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(page_html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME_PATH", "/usr/bin/google-chrome")
        browser = p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1080})
        page.goto("file://" + tmp.name)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(400)
        height = page.evaluate("document.body.firstElementChild.scrollHeight")
        page.screenshot(path=out_path)
        browser.close()
    print(f"rendered {out_path}; content height {height}px (must be 1080, else shorten the text)")


if __name__ == "__main__":
    main()
