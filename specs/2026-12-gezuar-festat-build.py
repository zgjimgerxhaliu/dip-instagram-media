import sys, random
sys.path.insert(0, "/home/claude/dip-instagram-media/tools")
from render_post import font_faces
from playwright.sync_api import sync_playwright
T="/home/claude/dip-instagram-media/tools"
NAVY="#032f89"; BLUE="#0479f6"; YEL="#f6de04"; OCEAN="#137dc5"; W="#fdfdfd"
def snow(w,h,n,seed):
    r=random.Random(seed); out=""
    for _ in range(n):
        s=r.choice([6,8,10,12,16]); out+=f'<div style="position:absolute;left:{r.randint(0,w)}px;top:{r.randint(0,h)}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{r.choice([.35,.5,.7,.9])}"></div>'
    return out
def flake(x,y,s,op=.9):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{op}" width="{s}" height="{s}" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"><path d="M32 4V60M8 18L56 46M8 46L56 18M32 4L26 10M32 4L38 10M32 60L26 54M32 60L38 54"/></svg>'
def pool(w):
    return f'''<svg width="{w}" viewBox="0 0 800 330">
<ellipse cx="400" cy="300" rx="400" ry="40" fill="#fdfdfd" opacity=".95"/>
<rect x="70" y="120" width="660" height="170" rx="26" fill="{OCEAN}"/>
<rect x="90" y="140" width="620" height="130" rx="16" fill="#1e8fe0"/>
<path d="M90 175H710M90 205H710M90 235H710" stroke="#137dc5" stroke-width="6"/>
<path d="M62 128 Q120 92 180 118 Q240 88 300 114 Q370 84 430 112 Q500 86 560 114 Q630 90 690 116 Q730 100 740 128 L740 140 L60 140 Z" fill="#fdfdfd"/>
<path d="M610 120 V40 a26 26 0 0 1 52 0" stroke="#fdfdfd" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M650 120 V40 a26 26 0 0 1 52 0" stroke="#fdfdfd" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>
</svg>'''
def page(w,h,story):
    top=380 if story else 70
    logo=150 if story else 120
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{font_faces()}body{{margin:0}}</style></head><body>
<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 30%,#0a4fbf 0%,{NAVY} 70%);font-family:Figtree">
{snow(w,h,70 if story else 45,7)}{flake(70,160 if story else 150,70)}{flake(w-150,140 if story else 230,56,.7)}{flake(w-220,top+560 if story else 520,40,.5)}
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="file://{T}/logo-disc.png" style="width:{logo}px;height:{logo}px">
<p style="margin:{40 if story else 26}px 0 0;color:{YEL};font-weight:900;font-size:{50 if story else 42}px;letter-spacing:.3em">GËZUAR FESTAT</p>
<p style="margin:{24 if story else 14}px 0 0;color:{W};font-weight:900;font-size:{124 if story else 104}px;line-height:{128 if story else 108}px">Pishina pushon.</p>
<p style="margin:0;color:{YEL};font-weight:900;font-size:{124 if story else 104}px;line-height:{128 if story else 108}px">Ju festoni.</p>
<div style="margin-top:{60 if story else 30}px">{pool(820 if story else 640)}</div>
<p style="margin:{40 if story else 18}px 0 0;color:{W};font-weight:700;font-size:{50 if story else 40}px;line-height:{62 if story else 50}px;max-width:{860 if story else 900}px">Ju urojmë festa të qeta me familjen.<br>Shihemi në pranverë, te uji.</p>
<p style="margin:{44 if story else 20}px 0 0;color:{YEL};font-weight:900;font-size:{48 if story else 38}px">And just swim.</p>
</div></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name,(w,h,st) in {"post":(1080,1080,False),"story":(1080,1920,True)}.items():
        open(f"{name}.html","w").write(page(w,h,st))
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto(f"file:///home/claude/festat/{name}.html"); pg.wait_for_timeout(400)
        print(name, pg.evaluate("document.querySelector('body > div > div:last-child').getBoundingClientRect().bottom"))
        pg.screenshot(path=f"{name}.png")
    b.close()
