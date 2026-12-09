"""Zgodbe (stories), vsebina izpostavljenih zgodb in naslovnice reelsov za @hungrygoat26 (1080 × 1920).

python cgp/ig_stories.py <izhodna_mapa>
  → <izhod>/zgodbe/*.jpg, <izhod>/izpostavljene/*.jpg, <izhod>/reelsi/*.jpg
Varna območja: zgodbe 250 px zgoraj in 300 px spodaj prekrije Instagram; naslovnica reela se v mreži profila
obreže na sredinskih 1080 × 1440, zato je besedilo med y 300 in 1600.
"""
import glob, sys
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve()
TMP = OUT / "_tmp"
for d in ("zgodbe", "izpostavljene", "reelsi", "_tmp"):
    (OUT / d).mkdir(parents=True, exist_ok=True)

F = (ROOT / "cgp" / "fonts").as_uri()
BRAND = (ROOT / "img" / "brand").as_uri()
LOGO = (ROOT / "Logotipi").as_uri()
W, H = 1080, 1920

# foto: (datoteka, središče x 0–1, zameglitve napisa KingsBox [(x0, y0, x1, y1)])
PHOTOS = {
    "4081": ("slike 2048px/REF_4081 - 2048px.JPG", .5, []),
    "4055": ("slike 2048px/REF_4055 - 2048px.JPG", .5, []),
    "4077": ("slike 2048px/REF_4077 - 2048px.JPG", .5, []),
    "4084": ("slike 2048px/REF_4084 - 2048px.JPG", .5, []),
    "4152": ("slike 2048px/REF_4152 - 2048px.JPG", .5, [(.05, .27, .27, .35)]),
    "4030": ("slike 2048px/REF_4030 - 2048px.JPG", .62, []),
    "4011": ("slike 2048px/REF_4011 - 2048px.JPG", .64, []),
    "jopa": ("img/foto/jopa-model.jpg", .5, []),
}


def prep(key):
    src, cx, blurs = PHOTOS[key]
    im = ImageOps.exif_transpose(Image.open(ROOT / src)).convert("RGB")
    w, h = im.size
    for x0, y0, x1, y1 in blurs:
        box = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(28)), box)
    cw = min(w, int(h * 9 / 16))
    x = int(min(max(cx * w - cw / 2, 0), w - cw))
    ch = int(cw * 16 / 9)
    im = im.crop((x, 0, x + cw, ch)).resize((W, H), Image.LANCZOS)
    if key != "jopa":
        im = ImageEnhance.Color(im).enhance(.8)
        im = ImageEnhance.Contrast(im).enhance(1.14)
        im = ImageEnhance.Brightness(im).enhance(.92)
    p = TMP / f"{key}.jpg"
    im.save(p, quality=92)
    return p.as_uri()


CSS = f"""
@font-face{{font-family:Anton;src:url({F}/Anton-Regular.ttf)}}
@font-face{{font-family:Inter;src:url({F}/Inter.ttf);font-weight:100 900}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0E0E0E}}
.s{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#0E0E0E;color:#F2EEE6;font-family:Inter,sans-serif}}
.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.shade{{position:absolute;inset:0;background:linear-gradient(to top,rgba(8,8,8,.97) 0%,rgba(8,8,8,.88) 34%,rgba(8,8,8,0) 62%),linear-gradient(to bottom,rgba(8,8,8,.75) 0%,rgba(8,8,8,0) 22%)}}
.grain{{position:absolute;inset:0;opacity:.09;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}
.pad{{position:absolute;left:90px;right:90px}}
.k{{font:700 28px/1.2 Inter;letter-spacing:.3em;text-transform:uppercase;color:#FF5A1F}}
.h{{font-family:Anton,Impact,sans-serif;text-transform:uppercase;line-height:.96}}
.h em{{font-style:normal;color:#FF5A1F}}
.sub{{font:500 38px/1.4 Inter;color:#D8D2C7}}
.li{{font:500 38px/1.35 Inter;color:#D8D2C7;padding:16px 0 16px 46px;position:relative}}
.li::before{{content:"";position:absolute;left:0;top:38px;width:26px;height:5px;background:#FF5A1F}}
.cta{{display:inline-block;background:#FF5A1F;color:#0E0E0E;font:800 34px Inter;letter-spacing:.06em;padding:22px 34px;border-radius:999px}}
.box{{position:absolute;left:90px;right:90px;border:3px dashed rgba(242,238,230,.35);border-radius:28px;display:grid;place-items:center;
  font:600 30px Inter;letter-spacing:.16em;text-transform:uppercase;color:rgba(242,238,230,.45)}}
.mark{{position:absolute;left:50%;transform:translateX(-50%);bottom:330px;width:120px}}
.line{{position:absolute;left:50%;transform:translateX(-50%);bottom:340px;height:56px}}
"""


def page(body, bg="#0E0E0E", grain=True):
    g = "<div class='grain'></div>" if grain else ""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s' style='background:{bg}'>{body}{g}</div></body></html>"


def photo(key, pos="center"):
    return f"<div class='bg' style=\"background-image:url('{prep(key)}');background-position:{pos}\"></div><div class='shade'></div>"


J = {}  # pot → html

# ---------- zgodbe: predloge ----------
J["zgodbe/01-nova-objava"] = page(f"""
<div class='pad' style='top:300px'><div class='k'>Nova objava</div>
<div class='h' style='font-size:150px;margin-top:20px'>Poglej<br><em>na profil.</em></div></div>
<div class='box' style='top:720px;height:760px'>Sem prilepi objavo</div>
<img class='line' src='{BRAND}/bm-line.svg' style='bottom:330px'>""")

J["zgodbe/02-vprasaj-trenerja"] = page(f"""
<div class='pad' style='top:300px'><div class='k'>Sobotni Q&amp;A</div>
<div class='h' style='font-size:170px;margin-top:20px'>Vprašaj<br><em>trenerja.</em></div>
<div class='sub' style='margin-top:30px'>Trening, prehrana, motivacija. Odgovorim na vse.</div></div>
<div class='box' style='top:1060px;height:360px'>Nalepka »Vprašanja«</div>
<img class='mark' src='{LOGO}/glavni-logotip.svg'>""")

J["zgodbe/03-anketa"] = page(f"""
<div class='pad' style='top:300px'><div class='k'>Anketa</div>
<div class='h' style='font-size:170px;margin-top:20px'>Zjutraj<br>ali <em>zvečer?</em></div>
<div class='sub' style='margin-top:30px'>Kdaj ti trening najbolj sede?</div></div>
<div class='box' style='top:1060px;height:300px'>Nalepka »Anketa«</div>
<img class='mark' src='{LOGO}/glavni-logotip.svg'>""")

J["zgodbe/04-obrok-dneva"] = page(f"""
<div class='pad' style='top:270px'><div class='k'>Obrok dneva</div>
<div class='h' style='font-size:118px;margin-top:16px'>Brez <em>tehtnice.</em></div></div>
<div class='box' style='top:560px;height:860px'>Sem prilepi fotografijo krožnika</div>
<div class='pad' style='bottom:330px;display:flex;justify-content:space-between;font:700 30px Inter;letter-spacing:.06em;text-transform:uppercase'>
<span>Dlan</span><span style='color:#FF5A1F'>·</span><span>Pest</span><span style='color:#FF5A1F'>·</span><span>2 pesti</span><span style='color:#FF5A1F'>·</span><span>Palec</span></div>""")

for n in range(10, 0, -1):
    boxes = "".join(f"<div style='aspect-ratio:1;border:6px solid #0E0E0E;background:{'transparent' if i < n else '#0E0E0E'}'></div>" for i in range(10))
    J[f"zgodbe/05-prosta-mesta-{n:02d}"] = page(f"""
<div class='pad' style='top:300px'><div class='k' style='color:#0E0E0E'>Ustanovni člani</div>
<div class='h' style='font-size:200px;margin-top:56px;color:#0E0E0E'>Še {n}<br>od 10.</div>
<div style='font:700 40px/1.4 Inter;color:#0E0E0E;margin-top:30px'>{'Prosto mesto' if n == 1 else 'Prosta mesta'} za prve člane.<br>Napiši GOAT v sporočilo.</div></div>
<div class='pad' style='top:1130px;display:grid;grid-template-columns:repeat(5,1fr);gap:22px'>{boxes}</div>""", bg="#FF5A1F")

# ---------- vsebina izpostavljenih zgodb ----------
def service(key, ph, kicker, title, items):
    li = "".join(f"<div class='li'>{x}</div>" for x in items)
    J[f"izpostavljene/{key}"] = page(photo(ph) + f"""
<div class='pad' style='bottom:330px'><div class='k'>{kicker}</div>
<div class='h' style='font-size:150px;margin-top:18px'>{title}</div>
<div style='margin-top:26px'>{li}</div>
<div style='margin-top:40px'><span class='cta'>Pogoji po dogovoru · DM »GOAT«</span></div></div>""")


service("1-1na1", "4077", "Osebni treningi", "1 na <em>1</em>",
        ["Pogovor o cilju in ocena gibanja", "Program po tvoji meri", "Tehnika pred težo, napredek vsak teden"])
service("2-online", "4030", "Kjerkoli si", "Online<br><em>coaching</em>",
        ["Program v aplikaciji z video vajami", "Popravki tehnike po tvojem videu", "Tedenski pregled in sporočila"])
service("3-skupine", "4152", "Skupinske vadbe", "Treniraj<br>s <em>čredo</em>",
        ["Največ 10 ljudi v skupini", "Moč, kondicija in tehnika", "Termini po dogovoru"])

por = [("1 dlan", "beljakovine"), ("1 pest", "ogljikovi hidrati"), ("2 pesti", "zelenjava"), ("1 palec", "maščobe")]
pr = "".join(f"<div style='display:flex;align-items:baseline;gap:34px;padding:30px 0;border-top:4px solid #0E0E0E'>"
             f"<div class='h' style='font-size:110px;width:380px;color:#0E0E0E'>{a}</div><div style='font:800 40px Inter;color:#0E0E0E'>{b}</div></div>" for a, b in por)
J["izpostavljene/4-hrana"] = page(f"""
<div class='pad' style='top:290px'><div class='k' style='color:#C23A0E'>Prehrana brez štetja kalorij</div>
<div class='h' style='font-size:150px;margin-top:20px;color:#0E0E0E'>Roka je tvoja<br><em>tehtnica.</em></div></div>
<div class='pad' style='top:820px'>{pr}<div style='border-top:4px solid #0E0E0E'></div>
<div style='font:600 32px/1.4 Inter;color:#5b5750;margin-top:30px'>Za en obrok. Natančno ti porcije prilagodim na treningu.</div></div>""", bg="#F2EEE6", grain=False)

J["izpostavljene/5-drop"] = page(photo("jopa", "center 30%") + f"""
<div class='pad' style='bottom:330px'><div class='k'>Hungry Goat Clothing</div>
<div class='h' style='font-size:190px;margin-top:18px'>Drop 02.<br><em>Kmalu.</em></div>
<div class='sub' style='margin-top:26px'>Jopa z rogovi na kapuci in majice Barbell Club, Feed the Beast, Earn Your Horns.</div></div>""")

# ---------- naslovnice reelsov ----------
def cover(key, ph, kicker, title, pos="center"):
    J[f"reelsi/{key}"] = page(photo(ph, pos) + f"""
<div class='pad' style='top:1080px'><div class='k'>{kicker}</div>
<div class='h' style='font-size:150px;margin-top:18px'>{title}</div></div>""")


cover("r1-prvi-trening", "4081", "1 na 1", "Prvi trening<br><em>z mano.</em>")
cover("c4-zadnja-ponovitev", "4055", "Hungry Goat", "Razlika je<br>v <em>zadnji.</em>")
cover("r2-online", "4030", "Online coaching", "Trener v<br>tvojem <em>žepu.</em>")
cover("c1-ritual", "4011", "5:30 zjutraj", "<em>Ritual.</em>")
cover("r3-skupine", "4084", "Skupinske vadbe", "Hungry<br><em>Goat.</em>")
# zmontirani videi (VIDEI v ig_data.py); V4 Online coaching uporabi r2-online
cover("v1-uvod", "4152", "Osebni trener · Maribor", "Kdo je<br><em>Hungry Goat?</em>")
cover("v2-osebni", "4081", "1 na 1", "Osebni<br><em>treningi.</em>")
cover("v3-vodene", "4055", "Maribor", "Vodene<br><em>vadbe.</em>")
cover("v5-stay-hungry", "4011", "Hungry Goat", "Stay<br><em>hungry.</em>")
J["reelsi/p1-kroznik"] = page(f"""
<div class='pad' style='top:560px'><div class='k' style='color:#C23A0E'>Prehrana</div>
<div class='h' style='font-size:170px;margin-top:20px;color:#0E0E0E'>Roka je<br>tvoja<br><em>tehtnica.</em></div></div>""", bg="#F2EEE6", grain=False)

with sync_playwright() as pw:
    exe = next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"), reverse=True)), None)
    b = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H})
    for name, html in J.items():
        f = TMP / (name.replace("/", "_") + ".html")
        f.write_text(html, encoding="utf-8")
        pg.goto(f.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(150)
        png = TMP / (name.replace("/", "_") + ".png")
        pg.screenshot(path=str(png))
        Image.open(png).convert("RGB").save(OUT / f"{name}.jpg", quality=92)
        print("✓", name)
    b.close()
