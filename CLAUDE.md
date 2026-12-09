# Hungry Goat — projekt Sadless Media

Uporabnik je Mihael Klevže (Sadless Media, Maribor), ki vodi Instagram, snemanje in spletno stran za stranko **Hungry Goat**. Z uporabnikom komuniciraj v slovenščini; dokumenti za stranko uporabljajo vikanje.

## Stranka
- Hungry Goat: licenciran osebni trener iz Maribora, trenira v **TNT Gym** (javno tega ne omenjamo). Ciljna skupina 25–50 let.
- Storitve: osebni treningi 1 na 1, online coaching, skupinske vadbe. Ločena znamka oblačil Hungry Goat Clothing (@hungrygoat.clothing).
- Gostovanje pri Neoservu (cPanel, uporabnik `hungrygoat`, SSL, Oranžni paket); coming soon stran je naložena v `public_html` (16. 10. 2026). **Domena hungrygoat.com NI naša:** registrirana je od 20. 4. 2006 pri Squarespace (tretja oseba, zaklenjena za prenos, poteče 20. 4. 2027). Uporabnik jo je »kupil« pri Neoservu, a jo Neoserv kaže le kot zunanjo domeno z gumbom »Prenos k nam« – naročilo je treba razčistiti s podporo Neoserva. Proste (16. 10. 2026): hungry-goat.com, hungrygoat.net, hungrygoatfit.com, hungrygoatcoach.com; hungrygoat.si po DNS verjetno prosta. hungrygoat.eu je zasedena. Spletna trgovina pride kasneje (WooCommerce na Neoservu).
- Paketa Sadless Media: Začetek 290 €/mesec, Rast 490 €/mesec. Cena spletne strani (590 €, s paketom Rast 490 €) je predlog, ki ga uporabnik še ni potrdil.

## Znamka
- **Glavni logotip (od 14. 10. 2026):** okrogel znak s kozlom, monogramom HG in napisom HUNGRY GOAT (`Logotipi/glavni-logotip*.svg`, `img/logo/logo-*.png`). Stari logotip (kozel s prekrižanimi rokami) je samo še v `Logotipi/arhiv/` in `img/logo/arhiv/` – ne uporabljaj ga več. Na glavni logotip ne dodajaj rogov.
- Barve: črna `#0E0E0E`, kost-bela `#F2EEE6`, oranžna `#FF5A1F`. Pisavi Anton (naslovi) in Inter.
- Slogan: »Ostani lačen. Postani GOAT.« / »Stay hungry. Become a GOAT.«
- Prehrana v vsebinah **brez štetja kalorij** (porcije z dlanjo/pestjo).
- Pri fotografijah se mora videti obraz ali vaja, nikoli samo noge. Na nekaterih fotografijah je napis »KingsBox«.
- Izjave strank na spletni strani so primeri — pred objavo jih je treba zamenjati s pravimi ali odstraniti.
- **Cen ne objavljamo nikjer** (navodilo uporabnika 9. 12. 2026): storitve so »po dogovoru«, na spletni strani »Pošlji povpraševanje«. Cene oblačil v `shop.html` še čakajo na odločitev.
- **TNT Gym ne omenjamo** (ne na spletni strani, ne na Instagramu, ne na coming soon) – samo Maribor.

## Struktura
- `index.html` — spletna stran (SL/EN), `?static` za posnetke zaslona.
- `shop.html` — mockup trgovine.
- `coming-soon/` — začasna stran za hungrygoat.com: samo napis COMING SOON na črnem in majhen glavni logotip spodaj, nič drugega (uporabnik želi popolnoma minimalistično, da se ne ve, kaj bo – brez imena, fotografij in podatkov). En sam `index.html` z vdelano pisavo in logotipom (SVG); naloži se v `public_html` na Neoservu. Predogled: https://klevzemihael-cpu.github.io/Hungry-goat-/coming-soon/
- `img/` — obdelane fotografije, `img/logo/` glavni logotip v PNG (`logo-badge` original, `logo-white`/`logo-orange` za temne podlage, `logo-black` za svetle), `img/products/` mockupi izdelkov.
- `slike 2048px/` — originalne fotografije s fotografiranja.
- `mockups/studio.html` + `render.ps1` — izris mockupov oblačil (`?p=<ključ>`, `?print=<ključ>`).
- `mockups/pdf/` — izdelava PDF predstavitev: `src/*.md` (izvoz iz dokumentov na claude.ai), `doc.html`, `build.py`, `capture.py`, `cuts.py`, `covers.py`.
- `Predstavitev/` — končni PDF-ji za stranko.
- `Dizajni PNG/` — vsi dizajni za tisk kot prosojni PNG (3000–3600 px) po mapah + Instagram in fotografije izdelkov.
- `Logotipi/` — vsi logotipi v SVG z jasnimi imeni. Glavni logotip (vir `img/logo/glavni-logotip-vir.png`, poslal uporabnik) vektorizira `cgp/vectorize_logo.py` (potrace, prosojno ozadje) in izdela tudi PNG v `img/logo/`. Po spremembi logotipa ponovno zaženi `premium.py`, `women.py`, `designs.py stay-hungry-metal ostani-lacen goat-acronym`, `mockups.py` + `export.py mock` in mockupe izdelkov iz `mockups/studio.html`. `img/brand/` — metal napisi (SVG) za spletno stran; `cgp/instagram/` — naslovnice izpostavljenih zgodb in predloga objave.
- `cgp/` — celostna grafična podoba in Drop 02 (fitnes × metal): `designs.py` (napisni logotipi, znaki, motivi za majice; vse v vektorju, besedilo v krivuljah), `mockups.py` (majice, jopa s kozjimi rogovi na kapuci), `lib.py` (pisave → krivulje, generator rogov, ročka), `export.py` (PNG za tisk 3600 px v `tisk/`, mockupi JPG v `mockupi/`), `predstavitev/` (stran za claude.ai). Zahteva `pip install fonttools uharfbuzz skia-pathops pillow playwright`. Pisave v `cgp/fonts/` (OFL). Barve za tisk: `WAYS=black,bone,orange python designs.py`. Metal smer (aktualna, po primerih uporabnika: black metal/deathcore merch): `bm.py` (napis s konicami, kapljami, trni, graviran rog) in `metal.py` (tiskovine `svg/bm-*.svg`, mockupi `mock/metal-*`). Brez pentagramov in obrnjenih križev, razen če uporabnik izrecno želi.

- `Instagram/` — vse za Instagram @hungrygoat26 (za uporabnika): `NAVODILA – Instagram Hungry Goat.pdf`, `Predogled profila.png`, `1 Profil/` (profilna slika, kaj vpisati, odgovori na DM), `2 Objave/` (17 map po vrsti od 9. 12. 2026: fotografije in zmontirani reelsi, slike/naslovnica + OPIS.txt), `3 Zgodbe (stories)/`, `4 Izpostavljene zgodbe/`, `5 Scenariji za nove reelse/` (ideje za naslednje snemanje), `6 URNIK OBJAV.txt`. Izdelava: `python cgp/ig_prep.py <prep>` → `python cgp/ig_posts.py <prep> <render>` → `python cgp/ig_stories.py <st>` → `python cgp/ig_folder.py <render> <st> Instagram` → `python cgp/ig_navodila.py Instagram`. Vsa besedila (bio, opisi, scenariji, DM odgovori) so v `cgp/ig_data.py`; vrstni red objav je `plan()` (fotografije OBJAVE + zmontirani videi VIDEI: HG_01_Uvod, HG_02_Osebni_treningi, HG_03_Vodene_vadbe, HG_04_Online_coaching, HG_05_Cinematic iz `D:\Claude\Video\hungry_goat` na računalniku uporabnika). Stran z načrtom: `cgp/predstavitev-instagram/` (POSTS/FIELDS iz ig_data). Paket za telefon (mapa za vsako objavo: slike/naslovnica, OPIS, NAVODILO): `python cgp/ig_paket.py Instagram <out>`; naložen na Google Drive uporabnika v mapo »Hungry Goat – Instagram po objavah« (https://drive.google.com/drive/folders/1lk3iLChP5VL8iBUI4Gm-ITH7unSEkmP6), kjer so v mapah reelsov tudi videi. Pri nalaganju slik na Drive vedno `disableConversionToGoogleType: true`, sicer jih Drive pretvori v dokumente. Instagram je uporabnik odprl 9. 12. 2026 kot **@hungrygoat26** (hungrygoat je bil zaseden; @hungrygoat.clothing še ni potrjen); objave nalaga sam (ni povezave za objavljanje).

Lokalni strežnik: `python -m http.server 8080` v korenu projekta (glej `.claude/launch.json`). Skripte za PDF in mockupe zahtevajo Chrome in tečejo na računalniku uporabnika.

## Dokumenti na claude.ai
- Predlog sodelovanja + Vsebinski brief: https://claude.ai/code/artifact/027e7200-019c-4e59-9fd3-210c475b55a7
- Scenariji za reelse in fotografije: https://claude.ai/code/artifact/1c145fe9-e52a-40df-a2bb-4749e5722b12
- Hungry Goat Clothing – ponudba in trgovina: https://claude.ai/code/artifact/d7a0d4b2-afe8-48d2-89f8-5276c95fb387
- Hungry Goat CGP (prva, čista smer – uporabnik jo je zavrnil kot preveč šablonsko): https://claude.ai/artifact/LyWJiju6krzeDG4DE49HwY
- Hungry Goat Metal (black metal napis, jopa z rogovi na kapuci – aktualna smer): https://claude.ai/artifact/Cs2jRhmu8mNRHbbus79JfP
- Scenariji snemanja – metal smer (reelsi za stranke, cinematic, prehrana, lansiranje obleke, oglasi, urnik): https://claude.ai/code/artifact/be9fe914-5563-417d-8c1a-990f375c743c
- Instagram @hungrygoat26 (predogled profila, 12 objav z opisi, načrt zagona iz nule): https://claude.ai/artifact/1hLRLUQVTABzQrZU6W3M2D
- Aplikacija Hungry Goat (osebni plan treningov in jedilnik; narejena v drugem pogovoru, izvorne kode ni v tem repozitoriju): https://claude.ai/artifact/VZJ6xxd8gjdpAW2j161Kym
- Predogled spletne strani (veja gh-pages): https://klevzemihael-cpu.github.io/Hungry-goat-/
- Canva (račun uporabnika), fotorealistični mockupi: jopa spredaj MAHWU2dR0t4, jopa zadaj MAHWU3ITocQ, Barbell Club MAHWU7TgAcY, Feed the Beast MAHWU6meJcM, Earn Your Horns MAHWU7fly2c, majica metal napis MAHWU7DmSKM, kapa s šiltom MAHWUwpJyoE, zimska kapa MAHWU2Nutvw; ilustracija kozla MAHWB6D0GX8, jopa studio MAHWCPwljG0, jopa na modelu MAHWCF5kFQE, majica s kozlom MAHWCOimzx8. media.canva.com je v okolju blokiran.
