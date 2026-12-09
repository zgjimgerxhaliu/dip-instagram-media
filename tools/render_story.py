"""Render a DIP Instagram Story image (1080 x 1920 PNG) from a JSON spec.

Usage:
    python3 tools/render_story.py spec.json stories/<file-name>.png

Layouts:
    {"layout": "alert", "post_image": "posts/<file>.png"}
        A "new post" alert: the feed post shown large, with "POSTIM I RI" above it and a line
        sending people to the profile. Publish about 2 hours after the post.
    {"layout": "tip", "headline": "...", "body": "...", "label": "KËSHILLË E JAVËS"}
        One fact on one screen. headline under about 40 characters, body under about 140.

Instagram covers about the top 250 px and bottom 340 px of a Story with its own controls,
so all content stays between those. Needs python3 with playwright and Chrome/Chromium.
"""
import html
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = html.escape


def nb(text):
    for short in (" i ", " e ", " a ", " u ", " të ", " në "):
        text = text.replace(short, short[:-1] + " ")
    return text


def build(spec):
    fonts = "".join(
        f"@font-face{{font-family:Figtree;font-weight:{w};src:url(file://{HERE}/fonts/figtree-latin-{w}-normal.woff2)}}"
        for w in (700, 800, 900))
    base = (f"<!doctype html><html lang='sq'><head><meta charset='utf-8'><style>{fonts}"
            "html,body{margin:0}"
            ".stage{width:1080px;height:1920px;box-sizing:border-box;padding:260px 72px 360px;background:#0479f6;"
            "display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;font-family:Figtree,sans-serif}"
            ".pill{margin:0;background:#f6de04;color:#032f89;border-radius:999px;padding:16px 40px;font-size:36px;"
            "line-height:40px;font-weight:900;letter-spacing:.08em}"
            "</style></head><body><div class='stage'>")
    if spec["layout"] == "alert":
        img = os.path.join(ROOT, spec["post_image"]) if not os.path.isabs(spec["post_image"]) else spec["post_image"]
        body = (f"<p class='pill'>POSTIM I RI</p>"
                f"<img src='file://{img}' style='width:880px;height:auto;max-height:1100px;object-fit:contain;border-radius:40px;display:block;"
                f"box-shadow:0 0 0 10px #fdfdfd'>"
                f"<p style='margin:0;color:#fff;font-size:44px;line-height:54px;font-weight:800;text-align:center'>"
                f"Shiko postimin në profilin tonë</p>")
    else:
        label = E(spec.get("label", "KËSHILLË E JAVËS"))
        body = (f"<img src='file://{HERE}/logo.png' style='width:240px;height:246px;display:block'>"
                f"<p class='pill'>{label}</p>"
                f"<div style='width:100%;box-sizing:border-box;background:#fdfdfd;border-radius:48px;padding:56px 56px;"
                f"display:flex;flex-direction:column;gap:24px'>"
                f"<p style='margin:0;color:#0479f6;font-size:64px;line-height:70px;font-weight:900'>{E(nb(spec['headline']))}</p>"
                f"<p style='margin:0;color:#032f89;font-size:40px;line-height:52px;font-weight:700'>{E(nb(spec['body']))}</p></div>"
                f"<p style='margin:0;color:#fff;font-size:36px;line-height:44px;font-weight:800'>And just swim.</p>")
    return base + body + "</div></body></html>"


def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(build(spec))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME_PATH", "/usr/bin/google-chrome")
        browser = p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + tmp.name)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        top, bottom = pg.evaluate(
            "(()=>{const k=[...document.querySelector('.stage').children].map(e=>e.getBoundingClientRect());"
            "return [Math.min(...k.map(r=>r.top)),Math.max(...k.map(r=>r.bottom))]})()")
        pg.screenshot(path=out)
        browser.close()
    ok = top >= 250 and bottom <= 1580
    print(f"rendered {out}; content spans {top:.0f}-{bottom:.0f}px "
          f"({'OK' if ok else 'TOO TALL: content enters the area Instagram covers; shorten the text'})")


if __name__ == "__main__":
    main()
