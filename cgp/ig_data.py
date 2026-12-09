"""Besedila za Instagram @hungrygoat26: profil, opisi objav, reelsi, zgodbe, odgovori na sporočila.
Uporabljajo jih ig_folder.py (mapa + navodila) in stran cgp/predstavitev-instagram.
Pravila: cen ne objavljamo (»po dogovoru«), TNT Gym ne omenjamo, brez povezave na hungrygoat.com."""

HT = {
    "trener": "#osebnitrener #osebnitrenermaribor #maribor #fitnesmaribor #hungrygoat",
    "prehrana": "#prehrana #zdravaprehrana #osebnitrenermaribor #maribor #hungrygoat",
    "obleka": "#hungrygoatclothing #gymwear #maribor #fitnes #hungrygoat",
    "skupine": "#skupinskevadbe #fitnesmaribor #osebnitrenermaribor #maribor #hungrygoat",
}

PROFIL = {
    "Uporabniško ime": "hungrygoat26",
    "Ime": "Hungry Goat | Osebni trener Maribor",
    "Kategorija": "Osebni trener",
    "Bio": "Licenciran osebni trener · Maribor\n1 na 1 · online coaching · skupinske vadbe\nPrehrana brez štetja kalorij\n🐐 Napiši GOAT v DM",
    "Povezava": "zaenkrat prazno (domena še ni urejena)",
    "Lokacija na objavah": "Maribor",
}

# (mapa, datum, naslov, [slike], ključniki, opis, opomba)
OBJAVE = [
    ("01", "sreda 9. 12.", "Portret", ["05-portret"], "trener",
     "Brez filtra. Brez bližnjic. Samo delo. 🐐\n\n📍 Maribor", ""),
    ("02", "sreda 9. 12.", "Prehrana", ["06-prehrana"], "prehrana",
     "Ne potrebuješ aplikacije za štetje kalorij. Imaš roko. ✋\n\nZa en obrok:\n– dlan beljakovin (meso, ribe, jajca, skuta)\n"
     "– pest ogljikovih hidratov (riž, krompir, kosmiči)\n– dve pesti zelenjave\n– palec maščob (olje, oreščki, avokado)\n\n"
     "Moški običajno podvojijo beljakovine, ogljikove hidrate in maščobe. Natančno ti porcije prilagodim na treningu.\n\n"
     "Shrani si za naslednje kosilo.", ""),
    ("03", "sreda 9. 12.", "No days off", ["07-no-days-off"], "trener",
     "No days off ne pomeni, da treniraš vsak dan.\n\nPomeni, da se vsak dan odločiš zase: trening, sprehod, dober obrok, 7 ur spanca.\n\n"
     "Kaj je danes tvoja zmaga? 👇", ""),
    ("04", "sreda 9. 12.", "Earn your horns", ["10-earn-your-horns"], "trener",
     "Nihče ti jih ne podari.\n\nRogovi zrastejo počasi – trening za treningom, teden za tednom.\n\nKaj je tvoj cilj za novo leto? 👇", ""),
    ("05", "sreda 9. 12.", "Mit (karusel)", ["09-mit", "09b-resnica"], "prehrana",
     "Mit: za rezultate moraš stradati. ❌\n\nStradanje ti vzame mišice, energijo in voljo. Kilogrami se vrnejo, ko spet ješ normalno.\n\n"
     "Kar deluje:\n– beljakovine v vsakem obroku\n– trening moči 3× na teden\n– 7 ur spanca ali več\n\nPošlji prijatelju, ki že tretji teden je samo solato.",
     "Karusel: obe sliki v isto objavo, po vrsti."),
    ("06", "sreda 9. 12.", "Uvod (pripni)", ["01-uvod"], "trener",
     "Ostani lačen. Postani GOAT. 🐐\n\nSem Hungry Goat – licenciran osebni trener iz Maribora. Pomagam ljudem med 25. in 50. letom, "
     "da postanejo močnejši, bolj fit in bolj samozavestni. Brez diet, ki jih ne zdržiš.\n\nTukaj boš našel treninge, prehrano brez "
     "štetja kalorij in zgodbe ljudi, ki so se odločili za spremembo.\n\n👉 Napiši GOAT v sporočilo in se pogovoriva o tvojem cilju.",
     "Objavi zadnjo ta dan in jo pripni (··· → Pripni na profil)."),
    ("07", "petek 11. 12.", "Citat", ["04-citat"], "trener",
     "Prvih deset ponovitev zmore vsak. Rezultat pride v zadnji, ko bi najraje odnehal.\n\n"
     "Kje ti najpogosteje zmanjka – na začetku, na sredini ali na koncu? Napiši v komentar 👇", ""),
    ("08", "ponedeljek 14. 12.", "Storitve (karusel, pripni)", ["02-storitve", "02a-1na1", "02b-online", "02c-skupine"], "trener",
     "Trije načini, kako lahko treniraš z mano 👇\n\n1 na 1 – osebni treningi v Mariboru: program po tvoji meri, tehnika pred težo.\n"
     "Online coaching – program v aplikaciji, popravki tehnike po videu in tedenski pregled.\n"
     "Skupinske vadbe – največ 10 ljudi, moč, kondicija in tehnika.\n\nPogoji so po dogovoru. Napiši GOAT v sporočilo in skupaj izbereva, kaj je zate.\n"
     "Shrani objavo, da jo najdeš kasneje.",
     "Karusel: 4 slike po vrsti. Pripni na profil."),
    ("09", "sreda 16. 12.", "Prvi posvet (pripni)", ["03-prvi-trening"], "trener",
     "Prvi posvet je na meni. Brez obveznosti. 🐐\n\nKaj te čaka:\n– pogovor o tvojem cilju\n– ocena gibanja in moči\n"
     "– predlog programa in pogojev\n\nNapiši GOAT v sporočilo in dogovoriva termin.",
     "Pripni na profil. Nato vrstni red pripetih uredi tako, da je Uvod prvi (navodila, poglavje 4)."),
    ("10", "petek 18. 12.", "Drop 02 kmalu", ["08-drop-teaser"], "obleka",
     "Drop 02 prihaja. 🐐\n\nJopa z rogovi na kapuci, majice Feed the Beast, Earn Your Horns in Barbell Club.\n\nSledi @hungrygoat.clothing in izveš prvi.",
     "Pred objavo preveri, da profil @hungrygoat.clothing obstaja. Če ne, odstrani zadnji stavek in označbo."),
    ("11", "ponedeljek 21. 12.", "Skupinske vadbe", ["11-skupinske"], "skupine",
     "Skupinske vadbe v Mariboru. 🐐\n\nMoč, kondicija in tehnika v skupini največ 10 ljudi. Za vse ravni pripravljenosti.\n\n"
     "Termini in pogoji po dogovoru – napiši SKUPINA v sporočilo.", ""),
    ("12", "sreda 23. 12.", "Prvih 10", ["12-prvih-10"], "trener",
     "Iščem prvih 10 ustanovnih članov. 🐐\n\nUstanovni člani dobijo posebne pogoje, ki ostanejo, dokler treniraš. "
     "V zameno deliš svojo zgodbo in napredek.\n\nKo je 10 mest zasedenih, ponudbe ni več. Prosta mesta sproti objavljam v zgodbah.\n\n"
     "Napiši GOAT v sporočilo.",
     "Od tega dne naprej vsak petek zgodba »Še X od 10« (predloge 05-prosta-mesta v mapi Zgodbe)."),
]

# (mapa, naslovnica, naslov, dolžina, scenarij, opis, ključniki)
REELSI = [
    ("01 R1 Prvi trening z mano", "r1-prvi-trening", "Prvi trening z mano", "30 s",
     "0–2 s   Kapuca z rogovi pade z glave, trener pogleda v kamero.   Napis: NE VEŠ, KJE ZAČETI?\n"
     "2–8 s   Stranka pride na trening, rokovanje, kratek pogovor.   Napis: 1. POGOVOR: CILJ IN ZDRAVJE\n"
     "8–16 s  Trener popravlja tehniko počepa, roka na hrbtu.   Napis: 2. TEHNIKA PRED TEŽO\n"
     "16–24 s Stranka zadnja ponovitev, trener: »ŠE ENA!«, speed ramp.   Napis: 3. NAPREDEK VSAK TEDEN\n"
     "24–30 s Plosk z rokami, oba v kamero.   Napis: BREZPLAČEN POSVET · DM »GOAT«\n\n"
     "Glasba: počasen metal riff, udarec na 16. sekundi.",
     "Prvi trening z mano. 🐐\n\n1. pogovor o cilju in zdravju\n2. tehnika pred težo\n3. napredek vsak teden\n\n"
     "Napiši GOAT v sporočilo in dogovoriva se za brezplačen posvet.", "trener"),
    ("02 P1 Roka je tvoja tehtnica", "p1-kroznik", "Roka je tvoja tehtnica", "20 s",
     "Prazen črn krožnik od zgoraj. Roka pokaže: dlan (piščanec), pest (riž), dve pesti (zelenjava), palec (olivno olje).\n"
     "Vsak del 3–4 s, napis ob vsakem: 1 DLAN · 1 PEST · 2 PESTI · 1 PALEC.\n"
     "Zadnji kader: poln krožnik.   Napis: ROKA JE TVOJA TEHTNICA\n\n"
     "Brez gramov, kalorij ali tehtnice na zaslonu.",
     "Ne potrebuješ tehtnice. Imaš roko. ✋\n\nDlan beljakovin, pest ogljikovih hidratov, dve pesti zelenjave, palec maščob.\n\n"
     "Shrani si in preizkusi pri naslednjem obroku.", "prehrana"),
    ("03 C4 Zadnja ponovitev", "c4-zadnja-ponovitev", "Razlika je v zadnji", "15 s",
     "En kader brez reza: zadnja ponovitev počepa, kamera kroži okoli trenerja.\n"
     "Zvok utripanja srca in težkega dihanja, na vrhu ponovitve pade glasba.\n"
     "Napis: RAZLIKA JE V ZADNJI.   Konec se zlije z začetkom (loop).",
     "Razlika je v zadnji ponovitvi. 🔁\n\nTisti, ko bi najraje odnehal. Takrat rasteš.", "trener"),
    ("04 R2 Online coaching", "r2-online", "Trener v tvojem žepu", "25 s",
     "0–3 s   Trener s telefonom v roki med serijo, zaslon proti kameri.   Napis: TRENER V TVOJEM ŽEPU\n"
     "3–10 s  Posnetek zaslona: program v aplikaciji, video vaje.   Napis: 1. PROGRAM ZATE\n"
     "10–17 s Trener snema glasovno sporočilo stranki.   Napis: 2. POPRAVKI TEHNIKE PO VIDEU\n"
     "17–22 s Tedenski klic, ročno napisan graf napredka.   Napis: 3. TEDENSKI PREGLED\n"
     "22–25 s Metal napis HUNGRY GOAT.   Napis: KJERKOLI SI · DM »GOAT«",
     "Nimaš časa za fitnes s trenerjem? Trener gre s tabo. 📱\n\n1. program zate v aplikaciji\n2. popravki tehnike po tvojem videu\n"
     "3. tedenski pregled\n\nPogoji po dogovoru – napiši GOAT v sporočilo.", "trener"),
    ("05 C1 Ritual", "c1-ritual", "Ritual", "45 s",
     "Ob 5:30 zjutraj, še v temi. Makro: budilka, roka zategne pas, kreda na dlaneh v protisvetlobi, dih pred vrati fitnesa.\n"
     "Težek mrtvi dvig v eni luči, obraz v napetosti, počasni posnetek (60 fps).\n"
     "Zadnji kader: trener potegne kapuco z rogovi na glavo, luč ugasne.   Napis: STAY HUNGRY\n\n"
     "Glasba: atmosferski uvod, na 30. sekundi breakdown.",
     "5:30. Še vedno tema. Še vedno lačen. 🐐\n\nStay hungry.", "trener"),
    ("06 R3 Skupinske vadbe", "r3-skupine", "Skupinske vadbe", "20 s",
     "Hiter rez 12 kadrov po 1,5 s: skupina skandira »HUNGRY – GOAT«, sinhroni burpeeji, veslanje v tekmi, high-five, znoj na tleh.\n"
     "Zadnji kader: vsi dvignejo roke v rogove (kazalec in mezinec).\n"
     "Napis: SKUPINSKE VADBE · TERMINI PO DOGOVORU · DM »SKUPINA«",
     "Treniraj s čredo. 🐐\n\nMoč, kondicija in tehnika v skupini največ 10 ljudi.\n\nTermini in pogoji po dogovoru – napiši SKUPINA v sporočilo.",
     "skupine"),
]

# Zmontirani videi (računalnik: D:\Claude\Video\hungry_goat; naloženi tudi na Google Drive).
# ključ: (datoteka, naslov, naslovnica, opis, ključniki)
VIDEI = {
    "V1": ("HG_01_Uvod.mp4", "Uvod", "v1-uvod",
           "Kdo je Hungry Goat? 🐐\n\nLicenciran osebni trener iz Maribora. Pomagam ti postati močnejši, bolj fit in bolj "
           "samozavesten – s treningom, ki ga zdržiš, in prehrano brez štetja kalorij.\n\n"
           "Osebni treningi 1 na 1, online coaching in vodene vadbe.\n\n👉 Napiši GOAT v sporočilo in začniva.", "trener"),
    "V2": ("HG_02_Osebni_treningi.mp4", "Osebni treningi", "v2-osebni",
           "Osebni trening 1 na 1. 💪\n\nProgram samo zate, tehnika pred težo in nekdo, ki te pripelje čez zadnjo ponovitev.\n\n"
           "Prvi posvet je brezplačen. Napiši GOAT v sporočilo in dogovoriva termin.", "trener"),
    "V3": ("HG_03_Vodene_vadbe.mp4", "Vodene vadbe", "v3-vodene",
           "Vodene vadbe v Mariboru. 🔥\n\nTreniraš v skupini, tehniko pa ti popravljam sproti. Moč, kondicija in energija, "
           "ki te nese do konca.\n\nTermini in pogoji po dogovoru – napiši SKUPINA v sporočilo.", "skupine"),
    "V4": ("HG_04_Online_coaching.mp4", "Online coaching", "r2-online",
           "Nimaš časa za fitnes s trenerjem? Trener gre s tabo. 📱\n\n1. program zate v aplikaciji\n2. popravki tehnike po tvojem videu\n"
           "3. tedenski pregled\n\nPogoji po dogovoru – napiši GOAT v sporočilo.", "trener"),
    "V5": ("HG_05_Cinematic.mp4", "Stay hungry", "v5-stay-hungry",
           "Stay hungry. 🐐\n\nNi bližnjic. Je samo delo – trening za treningom, dan za dnem.\n\nOstani lačen. Postani GOAT.", "trener"),
}

# Vrstni red vseh objav (fotografije iz OBJAVE + reelsi iz VIDEI). Objave ob 19:00.
# (vrsta, ključ, dan) – za fotografije je dan že v OBJAVE
_PLAN = [("objava", n, None) for n in ("01", "02", "03", "04", "05", "06")] + [
    ("reel", "V1", "četrtek 10. 12."), ("objava", "07", None), ("reel", "V2", "nedelja 13. 12."),
    ("objava", "08", None), ("reel", "V4", "torek 15. 12."), ("objava", "09", None),
    ("reel", "V5", "četrtek 17. 12."), ("objava", "10", None), ("reel", "V3", "nedelja 20. 12."),
    ("objava", "11", None), ("objava", "12", None),
]

NAVODILO_REEL = ("REEL\n1. Video in naslovnico iz te mape shrani na telefon.\n2. Instagram → + → Reel → izberi video.\n"
                 "3. Uredi naslovnico → Dodaj iz galerije → naslovnica.\n4. Prilepi opis, dodaj lokacijo Maribor, vklopi »Deli tudi v vir«.\n"
                 "5. Objavi ob 19:00 in reel deli v zgodbo.")


def plan():
    """Vse objave po vrsti: seznam slovarjev s št., dnevom, vrsto, naslovom, opisom, ključniki, opombo in slikami/videom."""
    obj = {o[0]: o for o in OBJAVE}
    out = []
    for i, (vrsta, k, dan) in enumerate(_PLAN, 1):
        st = f"{i:02d}"
        if vrsta == "objava":
            _, dan, naslov, slike, ht, opis, opomba = obj[k]
            out.append(dict(st=st, dan=dan, vrsta=vrsta, naslov=naslov, opis=opis, ht=ht, opomba=opomba, slike=slike, izvor=k))
        else:
            dat, naslov, cov, opis, ht = VIDEI[k]
            op = NAVODILO_REEL + ("\n\nVideo je velik (141 MB). Če imaš različico za telefon HG_05_Cinematic_tel.mp4, uporabi to."
                                  if k == "V5" else "")
            out.append(dict(st=st, dan=dan, vrsta=vrsta, naslov="REEL " + naslov, opis=opis, ht=ht, opomba=op,
                            video=dat, naslovnica=cov, izvor=k))
    return out


ZGODBE_TEDEN = [
    ("Ponedeljek", "Trening dneva – 3 kratki posnetki vaje z besedilom", "—"),
    ("Torek", "Anketa (predloga 03-anketa): »Zjutraj ali zvečer?«, »Koliko dni treniraš?«", "03-anketa"),
    ("Sreda", "Obrok dneva – fotografija krožnika na predlogi 04", "04-obrok-dneva"),
    ("Četrtek", "Za kulisami s strankami (samo z njihovim dovoljenjem)", "—"),
    ("Petek", "Prosta mesta: »Še X od 10« (od 23. 12. naprej)", "05-prosta-mesta-XX"),
    ("Sobota", "Vprašaj trenerja – nalepka »Vprašanja« (predloga 02)", "02-vprasaj-trenerja"),
    ("Nedelja", "Počitek, priprava obrokov, plan za teden", "—"),
]

ODGOVORI = """ODGOVORI NA SPOROČILA (DM)

Na »GOAT«:
Hej, hvala za sporočilo! 🐐 Da ti lahko predlagam najboljše, mi na kratko povej:
1. kaj je tvoj cilj,
2. koliko dni na teden lahko treniraš,
3. ali te zanima 1 na 1, online coaching ali skupinska vadba.
Potem se dogovoriva za brezplačen posvet, kjer se pogovoriva tudi o pogojih.

Na »SKUPINA«:
Super, da te zanima skupinska vadba! 🐐 Skupine so majhne, največ 10 ljudi. Termine in pogoje se dogovoriva osebno –
povej mi, kateri dnevi in ure ti najbolj ustrezajo, pa ti pošljem predlog.

Na »Koliko stane?«:
Pogoji so po dogovoru, ker vsak program pripravim posebej zate. Povej mi svoj cilj in koliko časa imaš,
pa ti na brezplačnem posvetu predstavim predlog in pogoje.

Na vprašanja o zdravju (poškodbe, bolezni, nosečnost):
Hvala, da poveš. Preden začneva, se o tem pogovoriva na posvetu. Pri zdravstvenih težavah se posvetuj tudi z zdravnikom.
"""
