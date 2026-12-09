import sys
sys.path.insert(0, "/home/claude/dip-instagram-media/tools")
from render_post import font_faces
from playwright.sync_api import sync_playwright
T="/home/claude/dip-instagram-media/tools"
LOGO=f"file://{T}/logo-disc.png"; B="file:///home/claude/launch/bucket.png"; TB="file:///home/claude/launch/tablet4.png"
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
RED="#df121b"
def price_html(n,size,col):
    return f'<p style="margin:0;font-weight:900;color:{col};line-height:1;display:flex;justify-content:center;align-items:flex-start"><span style="font-size:{size}px;letter-spacing:-3px">{n}</span><span style="font-size:{int(size*0.45)}px;margin:{int(size*0.08)}px 0 0 4px">€</span></p>'
def card(pako,kg,price,old,hero):
    if hero:
        return f'''<div style="position:relative;flex:1.18;background:{YEL};border:8px solid {NAVY};border-radius:34px;padding:76px 10px 40px;text-align:center;color:{NAVY};z-index:2;transform:translateY(-34px);box-shadow:0 26px 50px rgba(3,47,137,.45)">
<div style="position:absolute;top:-30px;left:18px;background:{NAVY};color:{YEL};font-weight:900;font-size:24px;letter-spacing:1px;padding:13px 20px;border-radius:30px;white-space:nowrap">MË E ZGJEDHURA</div>
<div style="position:absolute;top:-96px;right:-64px;width:150px;height:150px;border-radius:75px;background:{RED};color:{WHITE};transform:rotate(14deg);display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.3);border:5px dashed rgba(255,255,255,.7)"><span style="font-weight:800;font-size:24px;line-height:26px">KURSEN</span><span style="font-weight:900;font-size:56px;line-height:56px">9 €</span></div>
<p style="margin:0;font-weight:900;font-size:30px;letter-spacing:2px;color:{OCEAN}">{pako}</p>
<p style="margin:4px 0 0;font-weight:900;font-size:104px;line-height:104px">{kg}</p>
<p style="margin:26px 0 0;font-weight:900;font-size:50px;line-height:50px;color:{NAVY};opacity:.7"><span style="position:relative;display:inline-block">{old}<span style="position:absolute;left:-6px;right:-6px;top:52%;height:7px;background:{RED};transform:rotate(-14deg);border-radius:4px"></span></span></p>
<div style="margin:10px 0 0">{price_html(price,150,RED)}</div></div>'''
    return f'''<div style="position:relative;flex:1;background:{WHITE};border-radius:30px;padding:56px 8px 40px;text-align:center;color:{NAVY}">
<p style="margin:0;font-weight:900;font-size:26px;letter-spacing:2px;color:{OCEAN}">{pako}</p>
<p style="margin:4px 0 0;font-weight:900;font-size:80px;line-height:80px">{kg}</p>
<div style="margin:54px 0 0">{price_html(price,96,NAVY)}</div></div>'''
cards=card("1 PAKO","5 kg","39","",False)+card("2 PAKO","10 kg","69","78 €",True)+card("4 PAKO","20 kg","139","",False)
offer_inner=f'''<div style="position:absolute;inset:0;background:repeating-linear-gradient(-35deg,rgba(255,255,255,.06) 0 40px,rgba(255,255,255,0) 40px 80px)"></div>
<div style="position:relative">
<span class="k" style="background:{RED};color:{WHITE};font-size:30px">OFERTË · 1 - 30 PRILL</span>
<h1 style="color:{WHITE};font-size:88px;line-height:92px">Zgjidh<br>paketën tënde.</h1>
<img src="{B}" style="position:absolute;right:-10px;top:40px;width:280px;transform:rotate(8deg)">

<div style="display:flex;gap:18px;margin-top:180px;align-items:center;margin-left:-30px;margin-right:-30px">{cards}</div>
<div style="margin-top:36px;background:{NAVY};color:{WHITE};border-radius:30px;padding:28px 36px;font-weight:900;font-size:40px;text-align:center;display:flex;align-items:center;justify-content:center;gap:20px">
<svg width="64" height="44" viewBox="0 0 64 44" fill="none" stroke="{YEL}" stroke-width="5" stroke-linejoin="round"><path d="M3 6 H38 V32 H3 Z M38 14 H52 L61 24 V32 H38"/><circle cx="14" cy="36" r="5" fill="{NAVY}"/><circle cx="50" cy="36" r="5" fill="{NAVY}"/></svg>
<span>Dorëzim <span style="color:{YEL}">FALAS</span> në gjithë Kosovën</span></div>
<p style="margin:22px 0 0;text-align:center;color:{YEL};font-weight:900;font-size:34px">Porosit në DM ose WhatsApp</p></div>'''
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
