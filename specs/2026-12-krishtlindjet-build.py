import sys, random
sys.path.insert(0, "/home/claude/dip-instagram-media/tools")
from render_post import font_faces
from playwright.sync_api import sync_playwright
T="/home/claude/dip-instagram-media/tools"
NAVY="#032f89"; BLUE="#0479f6"; YEL="#f6de04"; OCEAN="#137dc5"; W="#fdfdfd"
def snow(w,h,n,seed):
    r=random.Random(seed); out=""
    for _ in range(n):
        s=r.choice([6,8,10,12,16]); out+=f'<div style="position:absolute;left:{r.randint(0,w)}px;top:{r.randint(0,h)}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{r.choice([.3,.45,.6,.8])}"></div>'
    return out
def tree(h):
    w=int(h*0.86)
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 430 500">
<path d="M215 30 L226 58 L256 58 L232 76 L241 104 L215 87 L189 104 L198 76 L174 58 L204 58 Z" fill="{YEL}"/>
<path d="M215 240 L390 430 L40 430 Z" fill="{OCEAN}" stroke-linejoin="round"/>
<path d="M215 170 L340 320 L90 320 Z" fill="{BLUE}" stroke-linejoin="round"/>
<path d="M215 110 L300 220 L130 220 Z" fill="{OCEAN}" stroke="{W}" stroke-width="0" stroke-linejoin="round"/>
<path d="M150 200 Q215 230 280 200" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>
<path d="M120 300 Q215 340 310 300" stroke="{YEL}" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M85 405 Q215 455 345 405" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>
<circle cx="190" cy="180" r="11" fill="{YEL}"/><circle cx="250" cy="250" r="12" fill="{W}"/><circle cx="160" cy="275" r="12" fill="{YEL}"/>
<circle cx="285" cy="360" r="13" fill="{YEL}"/><circle cx="140" cy="380" r="13" fill="{W}"/><circle cx="215" cy="345" r="12" fill="{W}"/>
<circle cx="230" cy="415" r="13" fill="{YEL}"/>
<rect x="190" y="430" width="50" height="50" rx="8" fill="{YEL}"/>
</svg>'''
def page(w,h,story):
    top=310 if story else 50
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{font_faces()}body{{margin:0}}</style></head><body>
<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 55%,#0a4fbf 0%,{NAVY} 72%);font-family:Figtree">
{snow(w,h,80 if story else 55,11)}
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="file://{T}/logo-disc.png" style="width:{140 if story else 110}px;height:{140 if story else 110}px">
<p style="margin:{30 if story else 18}px 0 0;color:{W};font-weight:900;font-size:{120 if story else 96}px;line-height:{122 if story else 98}px">Gëzuar</p>
<p style="margin:0;color:{YEL};font-weight:900;font-size:{120 if story else 96}px;line-height:{122 if story else 98}px">Krishtlindjet</p>
<div style="margin-top:{50 if story else 22}px">{tree(600 if story else 430)}</div>
<p style="margin:{40 if story else 16}px 0 0;color:{W};font-weight:700;font-size:{48 if story else 40}px;line-height:{60 if story else 50}px;max-width:960px">Ju urojmë festa të ngrohta me&nbsp;familjen.<br>Shihemi në pranverë, te uji.</p>
</div></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name,(w,h,st) in {"post":(1080,1080,False),"story":(1080,1920,True)}.items():
        open(f"{name}.html","w").write(page(w,h,st))
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto(f"file:///home/claude/festat2/{name}.html"); pg.wait_for_timeout(400)
        print(name, pg.evaluate("document.querySelector('body > div > div:last-child').getBoundingClientRect().bottom"))
        pg.screenshot(path=f"{name}.png")
    b.close()
