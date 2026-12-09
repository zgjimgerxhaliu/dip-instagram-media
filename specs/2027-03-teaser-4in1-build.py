import sys, os
sys.path.insert(0, "/home/claude/dip-instagram-media/tools")
from render_post import font_faces
from playwright.sync_api import sync_playwright
LOGO="file:///home/claude/dip-instagram-media/tools/logo-disc.png"
def bottle(label, n, tilt, cap):
    return f'''<div class="b">
<svg style="transform:rotate({tilt}deg)" width="132" height="220" viewBox="0 0 150 250">
 <rect x="52" y="6" width="46" height="34" rx="8" fill="{cap}"/>
 <rect x="58" y="38" width="34" height="22" fill="#fdfdfd" stroke="#032f89" stroke-width="5"/>
 <path d="M58 60 C20 78 18 96 18 120 L18 226 Q18 244 36 244 L114 244 Q132 244 132 226 L132 120 C132 96 130 78 92 60 Z" fill="#fdfdfd" stroke="#032f89" stroke-width="6"/>
 <rect x="18" y="138" width="114" height="62" fill="#e6f0fe"/>
 <text x="75" y="184" text-anchor="middle" font-family="Figtree" font-weight="900" font-size="44" fill="#032f89">{n}</text>
</svg><div class="l">{label}</div></div>'''
bs="".join([bottle("Klor",1,-7,"#f6de04"),bottle("Kundër algave",2,4,"#137dc5"),bottle("Kthjellues",3,-3,"#f6de04"),bottle("Stabilizues",4,6,"#137dc5")])
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{font_faces()}
*{{box-sizing:border-box}} body{{margin:0}}
.p{{width:1080px;height:1080px;background:#0479f6;font-family:Figtree;position:relative;overflow:hidden;padding:84px 80px}}
.logo{{position:absolute;right:72px;top:64px;width:150px;height:150px}}
.k{{display:inline-block;background:#032f89;color:#f6de04;font-weight:900;font-size:28px;letter-spacing:3px;padding:12px 26px;border-radius:40px}}
h1{{margin:34px 0 0;color:#fdfdfd;font-weight:900;font-size:80px;line-height:86px;max-width:960px}}
h1 span{{color:#f6de04}}
.row{{display:flex;justify-content:space-between;margin-top:96px;padding:0 6px}}
.b{{display:flex;flex-direction:column;align-items:center;width:200px}}
.l{{margin-top:14px;color:#fdfdfd;font-weight:800;font-size:28px;text-align:center}}
.foot{{position:absolute;left:80px;right:80px;bottom:76px;display:flex;align-items:center;justify-content:space-between}}
.pill{{background:#f6de04;color:#032f89;font-weight:900;font-size:36px;padding:20px 34px;border-radius:50px}}
.t{{color:#fdfdfd;font-weight:700;font-size:30px;opacity:.9}}
</style></head><body><div class="p">
<img class="logo" src="{LOGO}">
<div class="k">PRANVERA 2027</div>
<h1>4 produkte.<br>4 shishe.<br><span>4 mundësi për gabim.</span></h1>
<div class="row">{bs}</div>
<div class="foot"><div class="pill">Së shpejti: më thjesht.</div><div class="t">And just swim.</div></div>
</div></body></html>'''
open("t.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1080}); pg.goto("file:///home/claude/teaser/t.html"); pg.wait_for_timeout(500)
    print(pg.evaluate("document.querySelector('.row').getBoundingClientRect().bottom"), pg.evaluate("document.querySelector('.foot').getBoundingClientRect().top"))
    pg.screenshot(path="teaser.png"); b.close()
