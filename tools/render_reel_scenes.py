"""Render a 15-second DIP Reel in the "scenes" style: full-screen colour scenes with one big idea each,
large type for reading on a phone, and an optional pool that turns from green to blue across the steps.

Usage:
    python3 tools/render_reel_scenes.py spec.json reels/<file-name>.mp4

Spec:
{
  "music": "summer",                            # optional: "summer" (house, 122 bpm) or default (render_reel.py track)
  "pool": {"from": 2.6, "to": 10.0, "colour_from": "#3f8f3a", "colour_to": "#137dc5"},   # optional
  "scenes": [                                   # in order; each covers the one before it
    {"at": 0.0, "bg": "#f6de04",
     "number": "1",                             # optional giant number (yellow on dark, navy on light)
     "lines": [{"text": "Pranvera erdhi.", "size": 120, "colour": "#032f89", "at": 0.15}, ...],
     "images": [{"src": "tools/chlor90-tablet-cutout.png", "width": 500, "left": 290, "top": 700, "anim": "pop|spin|float", "at": 0.2}],
     "logo": false,                             # true = DIP logo centred (end card)
     "center": false,                           # true = text centred vertically (scenes without the pool)
     "raw": ""}                                 # optional raw HTML (absolute-positioned art); spec "css" adds keyframes, "pops" adds sound cues
  ]
}
Lines may set "html": true to use simple markup (for example a crossed-out price). Text sizes: hook 120-170 px, step text 90-110 px, secondary lines at least 64 px. Keep 3 to 6 words a line.
Content stays inside the safe area (x 90-920, y 260-1500), clear of Instagram's and TikTok's buttons and caption.
Music and timing are generated as in render_reel.py; a pop sounds on every scene and line.
"""
import html
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from render_reel import music, FPS, DUR, SR, nb  # noqa: E402
import wave  # noqa: E402
import numpy as np  # noqa: E402


def music_summer(path, pops):
    """A second original track: bright summer house, 122 bpm in A major, marimba melody, claps,
    pumping pads. Generated here, so no licence is needed."""
    n = int(SR * DUR)
    mix = np.zeros(n)
    beat = 60 / 122
    rng = np.random.default_rng(7)

    def add(sig, start, gain):
        i = int(start * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[: j - i] * gain

    def marimba(f, length=0.45):
        x = np.arange(int(SR * length)) / SR
        w = np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * 4 * f * x) * np.exp(-x * 40)
        return w * np.minimum(x / 0.002, 1) * np.exp(-x * 9)

    def kick():
        x = np.arange(int(SR * 0.3)) / SR
        f = 45 + 110 * np.exp(-x * 35)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 11)

    def clap():
        x = np.arange(int(SR * 0.18)) / SR
        nz = rng.standard_normal(len(x))
        env = np.exp(-x * 30) + 0.6 * np.exp(-np.maximum(x - 0.012, 0) * 30) * (x > 0.012)
        return (nz - np.convolve(nz, np.ones(4) / 4, "same")) * env

    def shaker():
        x = np.arange(int(SR * 0.05)) / SR
        nz = rng.standard_normal(len(x))
        return (nz - np.convolve(nz, np.ones(3) / 3, "same")) * np.exp(-x * 90)

    def pad(freqs, length):
        x = np.arange(int(SR * length)) / SR
        w = sum(np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2.005 * f * x) for f in freqs)
        pump = 0.35 + 0.65 * np.minimum((x % beat) / (beat * 0.55), 1)
        return w * pump * np.minimum(x / 0.05, 1)

    chords = [[220.0, 277.18, 329.63], [185.0, 220.0, 277.18], [146.83, 185.0, 220.0], [164.81, 207.65, 246.94]]
    bass = [110.0, 92.5, 73.42, 82.41]
    riff = [[880.0, 0, 659.25, 739.99, 0, 659.25, 554.37, 0], [739.99, 0, 554.37, 659.25, 0, 554.37, 440.0, 0],
            [587.33, 0, 739.99, 880.0, 0, 739.99, 659.25, 0], [659.25, 0, 830.61, 987.77, 0, 880.0, 830.61, 0]]
    end = 12.6
    bar = 4 * beat
    for b in range(int(end / bar) + 1):
        t0, k = b * bar, b % 4
        if t0 > end:
            break
        add(pad(chords[k], min(bar, end - t0 + 0.3)), t0, 0.05)
        for q in range(4):
            tq = t0 + q * beat
            if tq > end:
                break
            add(kick(), tq, 0.6)
            if q in (1, 3):
                add(clap(), tq, 0.16)
            add(np.sin(2 * np.pi * bass[k] * np.arange(int(SR * beat * 0.45)) / SR)
                * np.exp(-np.arange(int(SR * beat * 0.45)) / SR * 6), tq + beat / 2, 0.3)
        for e in range(8):
            te = t0 + e * beat / 2
            add(shaker(), te, 0.06)
            f = riff[k][e]
            if f and te < end and b >= 1:
                add(marimba(f), te, 0.16)
    for s in pops:
        add(marimba(1760.0, 0.2), s, 0.12)
    for i, f in enumerate([880.0, 1108.73, 1318.51, 1760.0]):
        add(marimba(f, 1.4), end + i * 0.08, 0.14)
    fade = np.ones(n)
    fade[: int(0.2 * SR)] = np.linspace(0, 1, int(0.2 * SR))
    fade[-int(1.2 * SR):] = np.linspace(1, 0, int(1.2 * SR))
    mix = mix * fade
    mix = mix / np.max(np.abs(mix)) * 0.8
    st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(st.tobytes())
from render_post import font_faces  # noqa: E402

E = html.escape
DARK = {"#032f89", "#0479f6", "#137dc5"}


def build(spec):
    css, body, pops = [], [], []
    for i, sc in enumerate(spec["scenes"]):
        at = sc["at"]
        pops.append(at)
        dark = sc["bg"].lower() in DARK
        inner = []
        if sc.get("logo"):
            inner.append(f'<img src="file://{HERE}/logo-disc-plain.png" style="width:420px;height:420px;'
                         f'animation:pop .5s cubic-bezier(.2,1.4,.4,1) {at + .1}s both">')
        if sc.get("number"):
            inner.append(f'<p class="num" style="color:{"#f6de04" if dark else "#032f89"};'
                         f'animation:pop .45s cubic-bezier(.2,1.4,.4,1) {at + .05}s both">{E(sc["number"])}</p>')
        if sc.get("raw"):
            inner.append(sc["raw"])
        for im in sc.get("images", []):
            t = at + im.get("at", 0.1)
            src = im["src"] if im["src"].startswith("/") else os.path.join(os.path.dirname(HERE), im["src"])
            anim = {"pop": f"pop .5s cubic-bezier(.2,1.4,.4,1) {t}s both",
                    "spin": f"pop .5s cubic-bezier(.2,1.4,.4,1) {t}s both, spin 6s linear {t}s infinite",
                    "float": f"pop .5s cubic-bezier(.2,1.4,.4,1) {t}s both, float 2.4s ease-in-out {t}s infinite"}[im.get("anim", "pop")]
            inner.append(f'<img src="file://{src}" style="position:absolute;left:{im["left"]}px;top:{im["top"]}px;'
                         f'width:{im["width"]}px;animation:{anim};filter:drop-shadow(0 24px 30px rgba(3,47,137,.35))">')
        for ln in sc.get("lines", []):
            t = at + ln.get("at", 0.2)
            if t - at > 0.3:
                pops.append(t)
            inner.append(f'<p class="ln" style="font-size:{ln["size"]}px;line-height:{int(ln["size"] * 1.05)}px;'
                         f'color:{ln["colour"]};animation:up .4s ease-out {t}s both">{ln["text"] if ln.get("html") else E(nb(ln["text"]))}</p>')
        align = "center" if sc.get("logo") else "flex-start"
        body.append(f'<section style="background:{sc["bg"]};z-index:{i + 1};align-items:{align};justify-content:{"center" if sc.get("logo") or sc.get("center") else "flex-start"};'
                    f'animation:in .25s ease-out {at}s both">{"".join(inner)}</section>')
    pool = spec.get("pool")
    if pool:
        a, b = pool["from"], pool["to"]
        css.append(f"@keyframes water{{from{{background:{pool['colour_from']}}}to{{background:{pool['colour_to']}}}}}"
                   f"@keyframes poolvis{{0%,100%{{opacity:1}}}}")
        body.append(f'<div class="pool" style="z-index:50;animation:in .25s ease-out {a}s both,'
                    f'out .2s ease-in {b}s forwards"><div class="water" style="animation:water {b - a - 1.2:.2f}s '
                    f'linear {a + .6:.2f}s both"><svg width="100%" height="60" viewBox="0 0 700 60" '
                    f'preserveAspectRatio="none"><path d="M0 30 Q87 0 175 30 T350 30 T525 30 T700 30" '
                    f'stroke="rgba(255,255,255,.7)" stroke-width="8" fill="none"/></svg></div></div>')
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{font_faces()}
*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:Figtree}}
section{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:300px 160px 420px 90px}}
.num{{margin:0 0 10px;font-size:300px;line-height:280px;font-weight:900}}
.ln{{margin:0 0 22px;font-weight:900;letter-spacing:-.01em}}
.pool{{position:absolute;left:90px;right:90px;top:1180px;height:300px;border:12px solid #fdfdfd;border-radius:36px;overflow:hidden}}
.water{{position:absolute;inset:0;padding-top:20px}}
@keyframes in{{from{{opacity:0;transform:translateY(40px)}}to{{opacity:1;transform:none}}}}
@keyframes out{{to{{opacity:0}}}}
@keyframes up{{from{{opacity:0;transform:translateY(50px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.4)}}to{{opacity:1;transform:none}}}}
@keyframes spin{{to{{rotate:360deg}}}}
@keyframes float{{0%,100%{{translate:0 0}}50%{{translate:0 -24px}}}}
{''.join(css)}{spec.get('css', '')}
</style></head><body>{''.join(body)}</body></html>"""
    pops += spec.get("pops", [])
    return page, sorted(set(round(p, 2) for p in pops))


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    page, pops = build(spec)
    work = tempfile.mkdtemp()
    hp = os.path.join(work, "reel.html")
    open(hp, "w", encoding="utf-8").write(page)
    silent = os.path.join(work, "video.mp4")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME_PATH", "/usr/bin/google-chrome")
        br = p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + hp)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
        worst = 0
        for sc in spec["scenes"]:
            t = (sc["at"] + 1.6) * 1000
            pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={t})")
            worst = max(worst, pg.evaluate("Math.max(0,...[...document.querySelectorAll('.ln')]"
                                           ".map(e=>e.scrollWidth-e.clientWidth))"))
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                               "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                               "-pix_fmt", "yuv420p", "-r", str(FPS), silent], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={i * 1000 / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait() != 0:
            sys.exit("video encode failed")
        br.close()
    wav = os.path.join(work, "music.wav")
    if spec.get("music") == "summer":
        music_summer(wav, pops)
    else:
        music(wav, pops, bool(spec.get("pool")))
    tmp = os.path.join(work, "final.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp])
    if r.returncode != 0:
        sys.exit("audio mux failed")
    os.replace(tmp, out)
    print(f"rendered {out}; {'OK' if worst == 0 else 'TEXT OVERFLOWS a line by %dpx: shorten it' % worst}")


if __name__ == "__main__":
    main()
