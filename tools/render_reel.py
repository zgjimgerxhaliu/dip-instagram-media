"""Render a 15-second DIP Instagram Reel (1080 x 1920, 30 fps, H.264 + AAC) from a JSON spec,
with an original, generated music track (no licence needed).

Usage:
    python3 tools/render_reel.py spec.json reels/<file-name>.mp4

Spec: the same fields as tools/render_post.py (layout qa | myth | steps, question, answer,
body or steps, tip [3 lines]), plus optional:
    pool:     "green" | "cloudy" | null   -> a pool whose water turns clear while the answer plays
    end_line: text under the logo on the end card (default "Kimikate për pishina private\\nnë Kosovë")

Timeline: 0-2.4 s question (the hook), 2.4-9.7 s answer, 10-12.6 s tip, 12.6-15 s end card.
Keep text short: question under about 60 characters, steps under about 45, body under about 120.
Needs python3 with playwright and numpy, ffmpeg, and Chrome/Chromium (CHROME_PATH, default /usr/bin/google-chrome).
"""
import html
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
FPS, DUR, SR = 30, 15.0, 44100


def nb(text):
    for short in (" i ", " e ", " a ", " u ", " të ", " në "):
        text = text.replace(short, short[:-1] + " ")
    return text


def build_html(spec):
    layout = spec["layout"]
    pool = spec.get("pool")
    has_pool = pool in ("green", "cloudy")
    start_col = {"green": "#3f8f3a", "cloudy": "#9fb3bf"}.get(pool, "#3f8f3a")
    mid_col = {"green": "#2f8a6f", "cloudy": "#6fa0bf"}.get(pool, "#2f8a6f")
    card_top = 1150 if has_pool else 860
    if layout == "myth":
        label = ('<p style="margin:0;flex:none;width:170px;text-align:center;background:#f6de04;color:#032f89;'
                 'border-radius:999px;padding:14px 0;font-size:32px;line-height:36px;font-weight:900;letter-spacing:.06em" '
                 'class="plus">MIT</p>')
        a_label = ('<p style="margin:0;align-self:flex-start;background:#0479f6;color:#fff;border-radius:999px;'
                   'padding:10px 26px;font-size:26px;line-height:30px;font-weight:900;letter-spacing:.06em">E VËRTETA</p>')
    else:
        label = ('<svg class="plus" width="96" height="96" viewBox="0 0 88 88" style="flex:none"><path d="M44 12V76M12 44H76" '
                 'stroke="#f6de04" stroke-width="18" stroke-linecap="round" fill="none"/></svg>')
        a_label = ""
    if layout == "steps":
        times = [3.4, 5.4, 7.4, 8.6][: len(spec["steps"])]
        rows = "".join(
            f'<div class="step" style="animation:slideUp .4s ease-out {t}s both"><p class="num">{i}</p>'
            f'<p class="t">{E(nb(s))}</p></div>'
            for i, (s, t) in enumerate(zip(spec["steps"], times), 1))
        pops = [0.15, 2.4] + times + [10.0]
    else:
        rows = (f'<p class="t" style="animation:slideUp .5s ease-out 4.2s both;font-size:38px;line-height:48px">'
                f'{E(nb(spec["body"]))}</p>')
        pops = [0.15, 2.4, 4.2, 10.0]
    t1, t2, t3 = (E(x) for x in spec["tip"])
    end_line = E(spec.get("end_line", "Kimikate për pishina private\nnë Kosovë")).replace("\n", "<br>")
    stars = "".join(
        f'<svg class="sp" style="left:{x}px;top:{y}px;animation:spark .5s ease-out {d}s both" viewBox="0 0 44 44">'
        f'<path d="M22 2 L26 18 L42 22 L26 26 L22 42 L18 26 L2 22 L18 18 Z" fill="#fdfdfd"/></svg>'
        for x, y, d in ((120, 120, 9.2), (420, 170, 9.4), (640, 100, 9.6)))
    pool_html = (f'<div class="pool"><div class="water"></div>{stars}<svg class="wave" viewBox="0 0 960 40" '
                 f'preserveAspectRatio="none"><path d="M0 20 Q60 0 120 20 T240 20 T360 20 T480 20 T600 20 T720 20 T840 20 T960 20" '
                 f'stroke="#fdfdfd" stroke-opacity=".55" stroke-width="6" fill="none"/></svg></div>') if has_pool else ""
    fonts = "".join(
        f"@font-face{{font-family:Figtree;font-weight:{w};src:url(file://{HERE}/fonts/figtree-latin-{w}-normal.woff2)}}"
        for w in (700, 800, 900))
    page = f"""<!doctype html><html lang="sq"><head><meta charset="utf-8"><style>{fonts}
html,body{{margin:0;background:#0479f6}}
.stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0479f6;font-family:Figtree,sans-serif}}
.logo{{position:absolute;left:440px;top:250px;width:200px;height:205px;animation:fadeIn .4s ease-out 0s both}}
.q{{position:absolute;left:64px;right:64px;top:500px;background:#137dc5;border-radius:48px;padding:36px 48px;display:flex;align-items:center;gap:32px;animation:popIn .5s cubic-bezier(.2,.9,.3,1.2) .15s both}}
.q h1{{margin:0;color:#fff;font-size:52px;line-height:60px;font-weight:800}}
.tailq{{position:absolute;left:56px;bottom:-26px;width:52px;height:28px;background:#137dc5;clip-path:polygon(0 0,100% 0,0 100%)}}
.pool{{position:absolute;left:140px;right:140px;top:790px;height:300px;border-radius:48px;border:14px solid #fdfdfd;overflow:hidden;animation:popIn .5s ease-out .6s both}}
.water{{position:absolute;inset:0;background:{start_col};animation:clear 5.8s ease-in-out 3.6s both}}
.wave{{position:absolute;left:-40px;right:-40px;top:40px;height:40px;animation:waveMove 2s linear 0s infinite}}
.sp{{position:absolute;width:44px;height:44px;opacity:0}}
.card{{position:absolute;left:64px;right:64px;top:{card_top}px;background:#fdfdfd;border-radius:48px;padding:36px 48px;display:flex;flex-direction:column;gap:22px;animation:popIn .45s cubic-bezier(.2,.9,.3,1.2) 2.4s both, fadeOut .3s ease-in 9.7s forwards}}
.card .head{{margin:0;color:#0479f6;font-size:60px;line-height:64px;font-weight:900}}
.step{{display:flex;align-items:center;gap:22px}}
.num{{margin:0;flex:none;width:60px;height:60px;border-radius:50%;background:#f6de04;color:#032f89;font-size:32px;line-height:60px;text-align:center;font-weight:900}}
.t{{margin:0;color:#032f89;font-size:36px;line-height:42px;font-weight:700}}
.tip{{position:absolute;left:64px;right:64px;top:{card_top}px;background:#137dc5;border-radius:48px;padding:44px 48px;display:flex;align-items:center;gap:28px;animation:popIn .45s cubic-bezier(.2,.9,.3,1.2) 10.0s both}}
.tip p{{margin:0;font-size:40px;line-height:50px;font-weight:800;color:#fff}}
.end{{position:absolute;inset:0;background:#0479f6;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;animation:fadeIn .5s ease-out 12.6s both}}
.end img{{width:460px;height:471px}}
.end p{{margin:0;color:#fff;font-size:44px;line-height:52px;font-weight:800;text-align:center}}
.plus{{animation:shake .5s ease-in-out .7s both}}
@keyframes popIn{{0%{{opacity:0;transform:translateY(60px) scale(.92)}}100%{{opacity:1;transform:none}}}}
@keyframes fadeIn{{0%{{opacity:0}}100%{{opacity:1}}}}
@keyframes fadeOut{{0%{{opacity:1}}100%{{opacity:0}}}}
@keyframes slideUp{{0%{{opacity:0;transform:translateX(-50px)}}100%{{opacity:1;transform:none}}}}
@keyframes clear{{0%{{background:{start_col}}}35%{{background:{mid_col}}}70%{{background:#1f86a8}}100%{{background:#137dc5}}}}
@keyframes waveMove{{0%{{transform:translateX(0)}}100%{{transform:translateX(-120px)}}}}
@keyframes spark{{0%{{opacity:0;transform:scale(.2)}}60%{{opacity:1;transform:scale(1.15)}}100%{{opacity:1;transform:scale(1)}}}}
@keyframes shake{{0%,100%{{transform:rotate(0)}}25%{{transform:rotate(-4deg)}}75%{{transform:rotate(4deg)}}}}
</style></head><body><div class="stage">
<img class="logo" src="file://{HERE}/logo-plain.png" alt="">
<div class="q">{label}<div style="width:3px;align-self:stretch;background:#f6de04;flex:none"></div><h1>{E(nb(spec["question"]))}</h1><div class="tailq"></div></div>
{pool_html}
<div class="card">{a_label}<p class="head">{E(spec["answer"])}</p>{rows}</div>
<div class="tip"><svg width="110" height="110" viewBox="0 0 96 96" style="flex:none"><circle cx="48" cy="48" r="44" stroke="#ffffff" stroke-width="5" fill="none"/><path d="M38 24H58M42 24V64a6 6 0 0 0 12 0V24M42 46H54" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
<div style="width:3px;align-self:stretch;background:#f6de04;flex:none"></div><div><p>{t1}</p><p style="color:#f6de04">{t2}</p><p>{t3}</p></div></div>
<div class="end"><img src="file://{HERE}/logo-plain.png" alt=""><p>{end_line}</p></div>
</div></body></html>"""
    return page, pops, has_pool


def music(path, pops, chime):
    n = int(SR * DUR)
    mix = np.zeros(n)
    beat = 60 / 112

    def env(length, a, d):
        x = np.arange(int(SR * length)) / SR
        return np.minimum(x / a, 1) * np.exp(-x / d)

    def add(sig, start, gain):
        i = int(start * SR)
        j = min(n, i + len(sig))
        if i < n:
            mix[i:j] += sig[: j - i] * gain

    def tone(f, length, pluck=False, a=0.005, d=0.25):
        x = np.arange(int(SR * length)) / SR
        w = np.sin(2 * np.pi * f * x)
        if pluck:
            w = w + 0.35 * np.sin(4 * np.pi * f * x) + 0.15 * np.sin(6 * np.pi * f * x)
        return w * env(length, a, d)

    def kick():
        x = np.arange(int(SR * 0.35)) / SR
        f = 50 + 90 * np.exp(-x * 30)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9)

    def hat():
        x = np.arange(int(SR * 0.06)) / SR
        noise = np.random.default_rng(1).standard_normal(len(x))
        return (noise - np.convolve(noise, np.ones(6) / 6, "same")) * np.exp(-x * 70)

    prog = [[261.63, 329.63, 392.0], [246.94, 293.66, 392.0], [220.0, 261.63, 329.63], [220.0, 261.63, 349.23]]
    bass = [130.81, 98.0, 110.0, 87.31]
    mel = [[659.25, 783.99, 880.0, 783.99], [587.33, 659.25, 783.99, 659.25],
           [523.25, 659.25, 783.99, 880.0], [698.46, 659.25, 587.33, 523.25]]
    for b in range(int(12.6 / (4 * beat)) + 1):
        t0, k = b * 4 * beat, b % 4
        for q in range(4):
            tq = t0 + q * beat
            if tq > 12.6:
                break
            add(kick(), tq, 0.55 if (b > 0 or q > 1) else 0.0)
            add(hat(), tq + beat / 2, 0.12)
            add(tone(bass[k], beat * 0.9, a=0.01, d=0.35), tq, 0.28)
            if b >= 1:
                add(tone(mel[k][q], beat * 0.8, True, 0.004, 0.18), tq, 0.10)
        for f in prog[k]:
            add(tone(f, 4 * beat, a=0.08, d=1.2), t0, 0.06)
    for s in pops:
        add(tone(1046.5, 0.12, a=0.002, d=0.04), s, 0.22)
    if chime:
        for i, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
            add(tone(f, 1.2, True, 0.003, 0.5), 9.2 + i * 0.09, 0.12)
    for f in [523.25, 659.25, 783.99, 1046.5]:
        add(tone(f, 2.4, a=0.02, d=1.0), 12.6, 0.08)
    fade = np.ones(n)
    fade[: int(0.3 * SR)] = np.linspace(0, 1, int(0.3 * SR))
    fade[-int(1.2 * SR):] = np.linspace(1, 0, int(1.2 * SR))
    mix = mix * fade
    mix = mix / np.max(np.abs(mix)) * 0.8
    st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(st.tobytes())


def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    page, pops, has_pool = build_html(spec)
    work = tempfile.mkdtemp()
    html_path = os.path.join(work, "reel.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(page)
    silent = os.path.join(work, "video.mp4")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME_PATH", "/usr/bin/google-chrome")
        browser = p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + html_path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
        # Overflow check at the busiest moment (all answer lines shown).
        pg.evaluate("document.getAnimations().forEach(a=>a.currentTime=9500)")
        card = pg.evaluate("(()=>{const r=document.querySelector('.card').getBoundingClientRect();return r.bottom})()")
        pg.screenshot(path=os.path.splitext(out)[0] + "-check.jpg", type="jpeg", quality=80)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                               "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                               "-pix_fmt", "yuv420p", "-r", str(FPS), silent], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={i * 1000 / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait() != 0:
            sys.exit("video encode failed")
        browser.close()
    wav = os.path.join(work, "music.wav")
    music(wav, pops, has_pool or spec["layout"] == "steps")
    tmp = os.path.join(work, "final.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp])
    if r.returncode != 0:
        sys.exit("audio mux failed")
    os.replace(tmp, out)
    note = "OK" if card <= 1600 else "TOO TALL: answer card reaches into Instagram's bottom overlay; shorten the text"
    print(f"rendered {out}; answer card bottom {card:.0f}px (limit 1600) {note}; "
          f"check frame saved next to it as -check.jpg (do not commit it)")


if __name__ == "__main__":
    main()
