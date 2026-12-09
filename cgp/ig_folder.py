"""Sestavi mapo »Instagram/« za @hungrygoat26: profil, objave po datumih (slike + opisi), zgodbe, izpostavljene,
scenariji za nove reelse, urnik in navodila (PDF).
Objave in zmontirani reelsi so po vrsti v »2 Objave« (vrstni red: plan() v ig_data.py).

python cgp/ig_folder.py <objave_render> <zgodbe_render> <izhod>
  objave_render = izhod iz ig_posts.py, zgodbe_render = izhod iz ig_stories.py
Pravila: cen ne objavljamo (»po dogovoru«), TNT Gym ne omenjamo, brez povezave na hungrygoat.com (domena ni naša).
"""
import glob, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = Path(sys.argv[1]).resolve()
ST = Path(sys.argv[2]).resolve()
OUT = Path(sys.argv[3]).resolve()

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ig_data import HT, PROFIL, REELSI, ZGODBE_TEDEN, ODGOVORI, plan  # noqa: E402


def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + "\n", encoding="utf-8")


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, dst)


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

# 1 Profil
copy(POSTS / "00-profilna-slika.jpg", OUT / "1 Profil" / "profilna-slika.jpg")
write(OUT / "1 Profil" / "PROFIL – kaj vpisati.txt",
      "UREDI PROFIL (Instagram → Uredi profil)\n\n" + "\n\n".join(f"{k}:\n{v}" for k, v in PROFIL.items()) +
      "\n\nProfesionalni račun: Nastavitve → Vrsta računa in orodja → Preklopi na profesionalni račun → Podjetje → kategorija Osebni trener."
      "\nGumbi za stik: e-pošta in/ali telefon trenerja (Uredi profil → Možnosti za stik).")
write(OUT / "1 Profil" / "ODGOVORI NA SPOROČILA.txt", ODGOVORI)

# 2 Objave – vse po vrsti (fotografije in reelsi)
for o in plan():
    d = OUT / "2 Objave" / f"{o['st']} – {o['dan']} – {o['naslov']}"
    if o["vrsta"] == "objava":
        for i, s in enumerate(o["slike"], 1):
            copy(POSTS / f"{s}.jpg", d / (f"{i}.jpg" if len(o["slike"]) > 1 else "slika.jpg"))
    else:
        copy(ST / "reelsi" / f"{o['naslovnica']}.jpg", d / "naslovnica.jpg")
        write(d / "VIDEO.txt", f"Video: {o['video']}\nNa računalniku: D:\\Claude\\Video\\hungry_goat\n"
                               "Na Google Drivu je video že v mapi te objave.")
    head = f"OBJAVA {o['st']} · {o['dan']} · {o['naslov']}\n" + (f"Opomba: {o['opomba']}\n" if o["opomba"] else "") + \
        "Lokacija: Maribor · objava ob 19:00\n\nOPIS (kopiraj vse spodaj):\n\n"
    write(d / "OPIS.txt", head + o["opis"] + "\n\n" + HT[o["ht"]])

# 3 Zgodbe
for f in sorted(glob.glob(str(ST / "zgodbe" / "*.jpg"))):
    copy(Path(f), OUT / "3 Zgodbe (stories)" / "Predloge" / Path(f).name)
write(OUT / "3 Zgodbe (stories)" / "URNIK ZGODB.txt",
      "ZGODBE – VSAK DAN, SUROVO IZ TELEFONA\n\n" + "\n".join(f"{d:<11} {t}" + (f"  → predloga {p}" if p != "—" else "") for d, t, p in ZGODBE_TEDEN) +
      "\n\nPredloge so ozadja: dodaj nalepko (anketa, vprašanja) ali fotografijo kot nalepko na prazno polje.\n"
      "Ob vsaki novi objavi: deli objavo v zgodbo (puščica pod objavo → Dodaj objavo v zgodbo) ali uporabi predlogo 01-nova-objava.\n"
      "Prosta mesta: vsak petek objavi tisto, ki pove, koliko mest je še prostih (05-prosta-mesta-10 = vseh 10 prostih).")

# 4 Izpostavljene
names = ["1-1na1", "2-online", "3-skupine", "4-hrana", "5-drop", "6-stranke"]
for i, n in enumerate(names, 1):
    copy(ROOT / "cgp" / "instagram" / f"highlight-{i}.png", OUT / "4 Izpostavljene zgodbe" / "Naslovnice" / f"{n}.png")
for f in sorted(glob.glob(str(ST / "izpostavljene" / "*.jpg"))):
    copy(Path(f), OUT / "4 Izpostavljene zgodbe" / "Vsebina" / Path(f).name)
write(OUT / "4 Izpostavljene zgodbe" / "NAVODILA.txt",
      "IZPOSTAVLJENE ZGODBE (krogi pod biom)\n\n"
      "1. Objavi zgodbo iz mape Vsebina (npr. 1-1na1.jpg).\n"
      "2. Na profilu tapni »+ Novo« pod biom, izberi to zgodbo, poimenuj (1 na 1, Online, Skupine, Hrana, Drop).\n"
      "3. Uredi izpostavljeno → Uredi naslovnico → izberi sliko iz mape Naslovnice (isto ime).\n\n"
      "Kasneje v vsako dodajaj nove zgodbe na to temo.\n"
      "»Stranke« ustvari šele, ko bodo prave zgodbe strank (z njihovim dovoljenjem). Izmišljenih izjav ne objavljamo.")

# 5 Scenariji za naslednja snemanja (zmontirani videi so že v 2 Objave)
covers = ST / "reelsi"
for mapa, cov, naslov, dolzina, scen, opis, ht in REELSI:
    d = OUT / "5 Scenariji za nove reelse" / mapa
    copy(covers / f"{cov}.jpg", d / "naslovnica.jpg")
    write(d / "SCENARIJ.txt",
          f"REEL · {naslov} · {dolzina} · 9:16 (1080 × 1920)\n\nIdeja za naslednje snemanje. Ko je video zmontiran, ga shrani v to mapo.\n"
          f"Naslovnica: naslovnica.jpg (Uredi naslovnico → Dodaj iz galerije).\n\nKADRI\n{scen}")
    write(d / "OPIS.txt", f"OPIS (kopiraj vse spodaj):\n\n{opis}\n\n{HT[ht]}")

# 6 Urnik
urnik = "URNIK OBJAV – @hungrygoat26\n\nVse objave ob 19:00. Zgodbe vsak dan.\n\n"
urnik += "\n".join(f"{o['dan']:<20} {o['st']} {o['naslov']}" for o in plan())
urnik += ("\n\nPo 23. 12.: ponedeljek fotografija ali karusel z nasvetom, sreda reel, petek reel ali fotografija."
          "\nNove reelse snemamo po scenarijih v mapi 5.")
write(OUT / "6 URNIK OBJAV.txt", urnik)
print("✓ mapa", OUT)
