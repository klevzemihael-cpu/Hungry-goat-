"""Paket za lažje nalaganje s telefona: vse slike v eni mapi po vrstnem redu + vsi opisi v eni datoteki.

python cgp/ig_paket.py <mapa Instagram> <izhodna mapa>
  → <izhod>/1 Objave po vrsti/01_9-12_Portret.jpg …, <izhod>/VSI OPISI.txt,
    <izhod>/2 Profil in izpostavljene/…, <izhod>/3 Zgodbe/…, <izhod>/4 Naslovnice reelsov/…
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cgp"))
from ig_data import HT, PROFIL, OBJAVE, REELSI  # noqa: E402

IG = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
if OUT.exists():
    shutil.rmtree(OUT)

slug = lambda t: re.sub(r"[^A-Za-z0-9ČŠŽčšž]+", "-", t.split(" (")[0]).strip("-")
datum = lambda d: d.split(" ", 1)[1].replace(". ", "-").rstrip(".")  # »sreda 9. 12.« → »9-12«

d = OUT / "1 Objave po vrsti"
d.mkdir(parents=True)
opisi = ["VSI OPISI – @hungrygoat26", "Kopiraj opis pod ustrezno objavo. Lokacija pri vsaki: Maribor.", ""]
for num, dan, naslov, slike, ht, opis, op in OBJAVE:
    src = next((IG / "2 Objave").glob(f"{num} – *"))
    imgs = sorted(src.glob("*.jpg"))
    names = []
    for i, f in enumerate(imgs, 1):
        n = f"{num}_{datum(dan)}_{slug(naslov)}" + (f"_{i}" if len(imgs) > 1 else "") + ".jpg"
        shutil.copy(f, d / n)
        names.append(n)
    opisi += ["=" * 60, f"{num} · {dan} · {naslov}", "Slike: " + ", ".join(names)] + ([f"Opomba: {op}"] if op else []) + \
             ["", opis, "", HT[ht], ""]
opisi += ["=" * 60, "REELSI (ko so videi zmontirani)", ""]
for mapa, cov, naslov, dolzina, scen, opis, ht in REELSI:
    opisi += [f"{mapa} · {dolzina}", "", opis, "", HT[ht], ""]
(OUT / "VSI OPISI.txt").write_text("\n".join(opisi).rstrip() + "\n", encoding="utf-8")

p = OUT / "2 Profil in izpostavljene"
p.mkdir()
shutil.copy(IG / "1 Profil" / "profilna-slika.jpg", p / "0_profilna-slika.jpg")
for f in sorted((IG / "4 Izpostavljene zgodbe" / "Naslovnice").glob("*.png")):
    shutil.copy(f, p / f"naslovnica_{f.name}")
for f in sorted((IG / "4 Izpostavljene zgodbe" / "Vsebina").glob("*.jpg")):
    shutil.copy(f, p / f"zgodba_{f.name}")
(p / "PROFIL.txt").write_text("\n\n".join(f"{k}:\n{v}" for k, v in PROFIL.items()) + "\n", encoding="utf-8")

shutil.copytree(IG / "3 Zgodbe (stories)" / "Predloge", OUT / "3 Zgodbe")
r = OUT / "4 Naslovnice reelsov"
r.mkdir()
for f in sorted((IG / "5 Reelsi (videi)").glob("*/naslovnica.jpg")):
    shutil.copy(f, r / f"{f.parent.name.replace(' ', '_')}.jpg")
print("✓", OUT, sum(1 for _ in OUT.rglob("*") if _.is_file()), "datotek")
