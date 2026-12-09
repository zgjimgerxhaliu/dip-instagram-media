import sys
sys.path.insert(0, "/home/claude/dip-instagram-media/tools")
from render_post import font_faces
from playwright.sync_api import sync_playwright
T="/home/claude/dip-instagram-media/tools"
LOGO=f"file://{T}/logo-disc.png"; B="file:///home/claude/launch/bucket.png"; TB="file:///home/claude/launch/tablet3.png"
NAVY="#032f89"; BLUE="#0479f6"; YEL="#f6de04"; OCEAN="#137dc5"; WHITE="#fdfdfd"
BIO='<p class="bio">Përdorni biocidet në mënyrë të sigurt. Lexoni gjithmonë etiketën para përdorimit.</p>'
css=f"""{font_faces()}*{{box-sizing:border-box}}body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Figtree;padding:80px}}
.logo{{position:absolute;right:70px;top:66px;width:130px;height:130px}}
.k{{display:inline-block;font-weight:900;font-size:28px;letter-spacing:3px;padding:12px 26px;border-radius:40px}}
h1{{margin:28px 0 0;font-weight:900;font-size:96px;line-height:98px}}
.bio{{position:absolute;left:80px;right:80px;bottom:40px;margin:0;font-size:22px;font-weight:700;opacity:.75}}
.swipe{{position:absolute;right:80px;bottom:80px;font-weight:900;font-size:72px;line-height:72px}}
"""
def page(inner,bg,col): return f'<div class="s" style="background:{bg};color:{col}">{inner}</div>'
s1=page(f'''<img class="logo" src="{LOGO}"><span class="k" style="background:{NAVY};color:{YEL}">E RE NGA DIP</span>
<h1 style="color:{WHITE}">Një tabletë.<br><span style="color:{YEL}">Katër punë.</span></h1>
<img src="{B}" style="position:absolute;left:190px;top:430px;width:700px">
<img src="{TB}" style="position:absolute;right:46px;top:960px;width:270px;transform:rotate(-12deg);filter:drop-shadow(0 18px 24px rgba(3,47,137,.45))">
<div style="position:absolute;left:80px;bottom:96px;background:{YEL};color:{NAVY};font-weight:900;font-size:34px;padding:18px 30px;border-radius:50px">Dorëzim falas në gjithë Kosovën</div>
<div class="swipe" style="color:{YEL}">→</div>''',BLUE,WHITE)
def fn(icon,t,sub):
    return f'''<div style="background:{WHITE};border-radius:36px;padding:40px 36px;height:400px;display:flex;flex-direction:column">
<div style="width:110px;height:110px;border-radius:55px;background:{YEL};display:flex;align-items:center;justify-content:center">{icon}</div>
<p style="margin:28px 0 0;color:{NAVY};font-weight:900;font-size:50px;line-height:54px">{t}</p>
<p style="margin:12px 0 0;color:{OCEAN};font-weight:700;font-size:30px;line-height:38px">{sub}</p></div>'''
ic=lambda p:f'<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
icons=[ic('<path d="M32 6 L54 14 V32 C54 46 44 54 32 58 C20 54 10 46 10 32 V14 Z"/><path d="M22 32 L29 39 L43 25"/>'),
 ic('<path d="M14 50 C14 30 30 14 52 12 C52 34 36 50 14 50 Z"/><path d="M12 54 L34 32"/>'),
 ic('<path d="M32 8 C32 8 14 30 14 42 A18 18 0 0 0 50 42 C50 30 32 8 32 8 Z"/><path d="M24 42 A8 8 0 0 0 32 50"/>'),
 ic('<circle cx="32" cy="32" r="12"/><path d="M32 4 V12 M32 52 V60 M4 32 H12 M52 32 H60 M12 12 L18 18 M46 46 L52 52 M12 52 L18 46 M46 18 L52 12"/>')]
grid="".join(fn(i,t,s) for i,(t,s) in zip(icons,[("Dezinfekton","Mban ujin të pastër nga mikrobet"),("Parandalon algat","Që uji të mos bëhet i gjelbërt"),("Kthjellon ujin","Ujë i kthjellët, fundi i dukshëm"),("Stabilizon klorin","Klori zgjat më shumë në diell")]))
s2=page(f'''<img src="{TB}" style="position:absolute;right:50px;top:40px;width:250px;transform:rotate(10deg)"><span class="k" style="background:{YEL};color:{NAVY}">4 NË 1</span>
<h1 style="color:{WHITE};font-size:84px;line-height:88px">Çfarë bën<br>një tabletë?</h1>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:56px">{grid}</div>
<div class="swipe" style="color:{YEL};bottom:40px">→</div>''',NAVY,WHITE)
def step(n,t):
    return f'''<div style="display:flex;align-items:center;gap:34px;margin-top:56px"><div style="flex:none;width:120px;height:120px;border-radius:60px;background:{YEL};color:{NAVY};font-weight:900;font-size:64px;display:flex;align-items:center;justify-content:center">{n}</div>
<p style="margin:0;color:{WHITE};font-weight:900;font-size:58px;line-height:64px">{t}</p></div>'''
s3=page(f'''<img class="logo" src="{LOGO}"><span class="k" style="background:{YEL};color:{NAVY}">SI PËRDORET</span>
<h1 style="color:{WHITE};font-size:84px;line-height:88px">Tre hapa.<br><span style="color:{YEL}">Pastaj noto.</span></h1>
<div style="margin-top:70px">{step(1,"Testo pH-in: 7,2 deri 7,6")}{step(2,"Vendose tabletën në skimer ose plluskues")}{step(3,"Lëre filtrin të punojë")}</div>
<p style="margin:90px 0 0;color:{WHITE};font-weight:800;font-size:40px;line-height:46px;opacity:.95">Sa tableta të duhen? Llogarite në kalkulator, lidhja në bio.</p>
{BIO}<div class="swipe" style="color:{YEL}">→</div>''',OCEAN,WHITE)
def card(size,desc,price,old,hero):
    bg=YEL if hero else WHITE
    badge=f'<div style="position:absolute;top:-26px;left:50%;transform:translateX(-50%);background:{NAVY};color:{YEL};font-weight:900;font-size:22px;letter-spacing:1px;padding:11px 18px;border-radius:30px;white-space:nowrap">MË E ZGJEDHURA</div>' if hero else ''
    oldp=f'<p style="margin:22px 0 0;font-weight:900;font-size:44px;line-height:44px;color:{OCEAN}"><span style="position:relative;display:inline-block">{old}<span style="position:absolute;left:-5px;right:-5px;top:50%;height:6px;background:#df121b;transform:rotate(-12deg);border-radius:4px"></span></span></p>' if old else '<p style="margin:22px 0 0;font-size:44px;line-height:44px">&nbsp;</p>'
    scale="transform:scale(1.07);z-index:2;box-shadow:0 20px 40px rgba(3,47,137,.35);" if hero else ""
    return f'''<div style="position:relative;flex:1;background:{bg};border-radius:34px;padding:62px 14px 44px;text-align:center;color:{NAVY};{scale}">{badge}
<p style="margin:0;font-weight:900;font-size:80px;line-height:80px">{size}</p><p style="margin:10px 0 0;font-weight:800;font-size:24px;color:{OCEAN}">{desc}</p>
{oldp}<p style="margin:6px 0 0;font-weight:900;font-size:{100 if hero else 92}px;line-height:100px">{price}</p></div>'''
cards=card("5 kg","Chlor90 4in1","39 €","",False)+card("10 kg","2 × 5 kg","69 €","78 €",True)+card("20 kg","4 × 5 kg","139 €","",False)
offer_inner=f'''<span class="k" style="background:{YEL};color:{NAVY}">OFERTA 1 - 30 PRILL</span>
<h1 style="color:{WHITE};font-size:84px;line-height:88px">Zgjidh<br>paketën tënde.</h1>
<img src="{B}" style="position:absolute;right:70px;top:150px;width:270px">
<div style="display:flex;gap:22px;margin-top:200px;align-items:stretch;margin-left:-20px;margin-right:-20px">{cards}</div>
<div style="margin-top:44px;background:{NAVY};color:{WHITE};border-radius:30px;padding:28px 36px;font-weight:900;font-size:38px;text-align:center">Dorëzim <span style="color:{YEL}">falas</span> në gjithë Kosovën</div>'''
s4=page(offer_inner+'<div class="swipe" style="color:'+YEL+';bottom:40px">→</div>',BLUE,WHITE)
s5=page(f'''<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<img src="{LOGO}" style="width:240px;height:240px">
<h1 style="color:{NAVY};font-size:100px;line-height:104px;margin-top:50px">Porosit tani.</h1>
<p style="margin:24px 0 0;color:{NAVY};font-weight:800;font-size:44px;line-height:56px">Na shkruaj në DM,<br>Messenger ose WhatsApp.</p>
<div style="margin-top:56px;background:{NAVY};color:{YEL};font-weight:900;font-size:40px;padding:24px 40px;border-radius:50px">Dorëzim falas në gjithë Kosovën</div>
<p style="margin:56px 0 0;color:{NAVY};font-weight:900;font-size:44px">And just swim.</p></div>
<p class="bio" style="color:{NAVY}">Përdorni biocidet në mënyrë të sigurt. Lexoni gjithmonë etiketën para përdorimit.</p>''',YEL,NAVY)
slides=[s1,s2,s3,s4,s5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350})
    for i,s in enumerate(slides,1):
        open(f"s{i}.html","w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{s}</body></html>")
        pg.goto(f"file:///home/claude/launch/s{i}.html"); pg.wait_for_timeout(300)
        print(i, pg.evaluate("document.querySelector('.s').scrollHeight"))
        pg.screenshot(path=f"slide{i}.png")
    b.close()
