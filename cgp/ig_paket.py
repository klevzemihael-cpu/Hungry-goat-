"""Paket za telefon (in Google Drive): ena mapa za vsako objavo po vrsti – slike ali naslovnica reela,
OPIS (samo besedilo za kopiranje) in NAVODILO (kjer je kaj posebnega). Videe na Drive doda uporabnik/Claude posebej.

python cgp/ig_paket.py <mapa Instagram> <izhodna mapa>
  → <izhod>/00 Profil in izpostavljene/…, <izhod>/01 – sreda 9. 12. – Portret/01_Portret.jpg + OPIS.txt …,
    <izhod>/Zgodbe (stories)/…, <izhod>/URNIK OBJAV.txt
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cgp"))
from ig_data import HT, PROFIL, ODGOVORI, plan  # noqa: E402

IG = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
if OUT.exists():
    shutil.rmtree(OUT)

slug = lambda t: re.sub(r"[^A-Za-z0-9ČŠŽčšž]+", "-", t.replace("REEL ", "").split(" (")[0]).strip("-")
write = lambda p, t: p.write_text(t.rstrip() + "\n", encoding="utf-8")

p = OUT / "00 Profil in izpostavljene"
p.mkdir(parents=True)
shutil.copy(IG / "1 Profil" / "profilna-slika.jpg", p / "0_profilna-slika.jpg")
for f in sorted((IG / "4 Izpostavljene zgodbe" / "Naslovnice").glob("*.png")):
    shutil.copy(f, p / f"naslovnica_{f.name}")
for f in sorted((IG / "4 Izpostavljene zgodbe" / "Vsebina").glob("*.jpg")):
    shutil.copy(f, p / f"zgodba_{f.name}")
write(p / "PROFIL.txt", "\n\n".join(f"{k}:\n{v}" for k, v in PROFIL.items()))
write(p / "ODGOVORI NA SPOROČILA.txt", ODGOVORI)

for o in plan():
    d = OUT / f"{o['st']} – {o['dan']} – {o['naslov']}"
    d.mkdir()
    base = f"{o['st']}_{slug(o['naslov'])}"
    if o["vrsta"] == "objava":
        src = next((IG / "2 Objave").glob(f"{o['st']} – *"))
        imgs = sorted(src.glob("*.jpg"))
        for i, f in enumerate(imgs, 1):
            shutil.copy(f, d / (base + (f"_{i}" if len(imgs) > 1 else "") + ".jpg"))
    else:
        shutil.copy(next((IG / "2 Objave").glob(f"{o['st']} – *")) / "naslovnica.jpg", d / f"{base}_naslovnica.jpg")
    write(d / "OPIS.txt", o["opis"] + "\n\n" + HT[o["ht"]])
    if o["opomba"]:
        write(d / "NAVODILO.txt", f"{o['st']} · {o['dan']} · {o['naslov']}\n\n{o['opomba']}\n\nLokacija: Maribor · objava ob 19:00")

shutil.copytree(IG / "3 Zgodbe (stories)" / "Predloge", OUT / "Zgodbe (stories)")
shutil.copy(IG / "3 Zgodbe (stories)" / "URNIK ZGODB.txt", OUT / "Zgodbe (stories)" / "URNIK ZGODB.txt")
shutil.copy(IG / "6 URNIK OBJAV.txt", OUT / "URNIK OBJAV.txt")
print("✓", OUT, sum(1 for _ in OUT.rglob("*") if _.is_file()), "datotek")
