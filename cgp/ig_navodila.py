"""Navodila za Instagram @hungrygoat26 v PDF (A4).  python cgp/ig_navodila.py <mapa Instagram>"""
import glob, html, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cgp"))
from ig_data import PROFIL, ZGODBE_TEDEN, ODGOVORI, plan  # noqa: E402

OUT = Path(sys.argv[1]).resolve()
F = (ROOT / "cgp" / "fonts").as_uri()
e = lambda t: html.escape(t).replace("\n", "<br>")

TYPES = {"01": "Fotografija", "02": "Prehrana", "03": "Motivacija", "04": "Motivacija", "05": "Karusel (2)", "06": "Uvod · pripni",
         "07": "Citat", "08": "Karusel (4) · pripni", "09": "Ponudba · pripni", "10": "Obleka", "11": "Skupinske vadbe", "12": "Ustanovni člani"}

PLAN = plan()
urnik = "".join(f"<tr><td>{e(o['dan'])}</td><td class='n'>{o['st']}</td><td>{e(o['naslov'].split(' (')[0])}</td>"
                f"<td>{TYPES[o['izvor']] if o['vrsta'] == 'objava' else 'Reel (video)'}</td></tr>" for o in PLAN)
videi = "".join(f"<tr><td class='n'>{o['st']}</td><td><b>{e(o['naslov'][5:])}</b></td><td>{e(o['dan'])}</td><td>{e(o['video'])}</td></tr>"
                for o in PLAN if o["vrsta"] == "reel")
zgodbe = "".join(f"<tr><td><b>{d}</b></td><td>{e(t)}</td></tr>" for d, t, _ in ZGODBE_TEDEN)
odg = "".join(f"<div class='dm'><b>{e(b.split(':')[0])}</b><p>{e(b.split(':', 1)[1].strip())}</p></div>" for b in ODGOVORI.split("\n\n")[1:])
profil = "".join(f"<tr><td><b>{e(k)}</b></td><td>{e(v)}</td></tr>" for k, v in PROFIL.items())

DOC = f"""<!doctype html><html lang="sl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url({F}/Anton-Regular.ttf)}}
@font-face{{font-family:Inter;src:url({F}/Inter.ttf);font-weight:100 900}}
@page{{size:A4;margin:16mm 16mm 18mm}}
*{{box-sizing:border-box}}
body{{margin:0;font:400 10pt/1.55 Inter,sans-serif;color:#141312}}
h1,h2{{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;line-height:1;margin:0}}
h2{{font-size:24pt;margin:0 0 4mm;break-after:avoid}}
h2 em,h1 em{{font-style:normal;color:#FF5A1F}}
h3{{font:800 10pt Inter;letter-spacing:.12em;text-transform:uppercase;margin:5mm 0 2mm;break-after:avoid}}
.k{{font:700 8pt Inter;letter-spacing:.28em;text-transform:uppercase;color:#E2460F;margin-bottom:2mm}}
section{{break-before:page}}
p{{margin:0 0 3mm;max-width:165mm}}
ol,ul{{margin:0 0 3mm;padding-left:6mm}} li{{margin:1mm 0}}
table{{width:100%;border-collapse:collapse;margin:2mm 0 4mm;font-size:9.5pt}}
th,td{{text-align:left;vertical-align:top;padding:2.2mm 3mm;border-bottom:.3mm solid #d9d4ca}}
th{{font:700 7.5pt Inter;letter-spacing:.16em;text-transform:uppercase;color:#6b665e;background:#f2eee6}}
td.n{{font-family:Anton,sans-serif;font-size:12pt;color:#E2460F;width:12mm}}
.box{{background:#f2eee6;border-left:1.2mm solid #FF5A1F;padding:3mm 4mm;margin:3mm 0;break-inside:avoid}}
.rule{{display:grid;grid-template-columns:7mm 1fr;gap:2mm;margin:1.6mm 0}} .rule b{{color:#E2460F}}
.cover{{height:263mm;background:#0E0E0E;color:#F2EEE6;margin:-16mm -16mm 0;padding:28mm 22mm;display:flex;flex-direction:column;justify-content:space-between;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}}
.cover h1{{font-size:54pt;line-height:.95}}
.cover img{{width:42mm}}
.tree{{font:500 9pt/1.7 ui-monospace,Menlo,monospace;background:#f2eee6;padding:4mm 5mm;white-space:pre;-webkit-print-color-adjust:exact}}
.two{{display:grid;grid-template-columns:70mm 1fr;gap:8mm;align-items:start}}
.two img{{width:70mm;border-radius:6mm}}
.dm{{break-inside:avoid;margin:0 0 3mm}} .dm p{{margin:1mm 0 0;background:#f2eee6;padding:3mm 4mm;-webkit-print-color-adjust:exact}}
th,.box{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style></head><body>

<div class="cover">
  <div><img src="{(ROOT / 'Logotipi' / 'glavni-logotip-bela.svg').as_uri()}"></div>
  <div><div class="k" style="color:#FF5A1F">Sadless Media × Hungry Goat</div>
  <h1>Instagram<br><em>@hungrygoat26</em></h1>
  <p style="margin-top:6mm;font-size:12pt;color:#cfc9be">Navodila: kako profil izgleda, kaj kam napisati in naložiti, urnik objav, zgodbe, reelsi in sporočila.</p></div>
  <div style="font:600 9pt Inter;letter-spacing:.2em;text-transform:uppercase;color:#8c877f">December 2026 · Maribor</div>
</div>

<section style="break-before:page">
<div class="k">01</div><h2>Kaj je v <em>mapi</em></h2>
<div class="tree">Instagram/
├─ NAVODILA – Instagram Hungry Goat.pdf   ← ta dokument
├─ Predogled profila.png                  ← tako naj profil izgleda
├─ 1 Profil/              profilna slika, kaj vpisati, odgovori na sporočila
├─ 2 Objave/              17 map po vrsti: fotografije in reelsi + OPIS.txt
├─ 3 Zgodbe (stories)/    predloge za zgodbe + urnik zgodb
├─ 4 Izpostavljene zgodbe/  naslovnice + vsebina za kroge pod biom
├─ 5 Scenariji za nove reelse/  ideje za naslednje snemanje
└─ 6 URNIK OBJAV.txt</div>
<p>V vsaki mapi objave so slike (pri karuselu oštevilčene 1, 2, 3 … v vrstnem redu) in <b>OPIS.txt</b>: kopirajte celoten opis s ključniki in ga prilepite pod objavo. Pri reelsih je v mapi naslovnica, opis in ime videa. Na Google Drivu je v mapi vsake objave tudi sam video.</p>
<div class="box"><b>Tri pravila, ki veljajo povsod:</b> cen ne objavljamo (vse je »po dogovoru«), TNT Gym ne omenjamo, v bio ne dajemo povezave na hungrygoat.com (domena ni naša).</div>

</section>

<section>
<div class="k">02</div><h2>Kako naj profil <em>izgleda</em></h2>
<div class="two"><img src="{(OUT / 'Predogled profila.png').as_uri()}">
<div><p>Tako bo profil izgledal 23. 12. (predogled kaže fotografije; reelsi se v mreži pokažejo z naslovnico). Mreža izmenjuje fotografije, temne grafike, svetlo prehransko objavo in oranžno ponudbo, zato deluje kot celota.</p>
<ul><li><b>Zgoraj pripete 3 objave:</b> Uvod, Storitve, Prvi posvet. To so prve, ki jih vidi nov obiskovalec.</li>
<li><b>Profilna slika:</b> glavni logotip na črni podlagi.</li>
<li><b>Izpostavljene zgodbe:</b> 1 na 1, Online, Skupine, Hrana, Drop (Stranke pride, ko bodo prave zgodbe strank).</li>
<li>Mreža profila slike obreže na 3:4, zato je pomembno besedilo na objavah na sredini.</li></ul></div></div>
</section>

<section>
<div class="k">03</div><h2>Nastavitev <em>profila</em></h2>
<ol>
<li><b>Profesionalni račun:</b> Nastavitve → Vrsta računa in orodja → Preklopi na profesionalni račun → Podjetje → kategorija Osebni trener.</li>
<li><b>Profilna slika:</b> Uredi profil → Uredi sliko → <i>1 Profil/profilna-slika.jpg</i>.</li>
<li><b>Ime, bio in ostalo</b> vpišite točno tako (besedilo za kopiranje je v <i>1 Profil/PROFIL – kaj vpisati.txt</i>):</li></ol>
<table><tr><th style="width:42mm">Polje</th><th>Vsebina</th></tr>{profil}</table>
<ol start="4">
<li><b>Gumbi za stik:</b> Uredi profil → Možnosti za stik → e-pošta in/ali telefon trenerja.</li>
<li><b>Izpostavljene zgodbe:</b> po navodilih v poglavju 7.</li>
<li><b>Samodejni odgovor:</b> Nastavitve → Orodja za podjetja → Shranjeni odgovori. Shranite odgovore iz poglavja 9 (bližnjica npr. »goat«).</li></ol>
</section>

<section>
<div class="k">04</div><h2>Kako <em>objaviti</em></h2>
<h3>Objava ali karusel</h3>
<ol><li>Slike iz mape objave shranite na telefon (pri karuselu vse po vrsti).</li>
<li>Instagram → <b>+</b> → Objava → izberite sliko. Pri karuselu tapnite <b>Izberi več</b> in slike izberite po vrsti 1, 2, 3 …</li>
<li>Obrez pustite 4:5 (celotna slika), filtrov ne dodajajte.</li>
<li>Prilepite opis iz <b>OPIS.txt</b> (z ključniki na koncu).</li>
<li><b>Dodaj lokacijo:</b> Maribor.</li>
<li>Deli. Takoj zatem objavo delite v zgodbo (puščica pod objavo → Dodaj objavo v zgodbo).</li></ol>
<h3>Pripenjanje na vrh profila</h3>
<p>Na objavi tapnite <b>···</b> → <b>Pripni na profil</b>. Pripnete lahko 3 objave; zadnja pripeta se pokaže prva. Ko so pripete vse tri (16. 12.), jih po potrebi odpnite in pripnite v vrstnem redu <b>Prvi posvet → Storitve → Uvod</b>, da je Uvod prvi levo.</p>
<h3>Načrtovanje vnaprej</h3>
<p>Objavo lahko pripravite vnaprej: pri ustvarjanju objave odprite <b>Več možnosti</b> (ali Napredne nastavitve) → <b>Načrtuj to objavo</b> in izberite dan in uro (19:00). Druga možnost je Meta Business Suite na računalniku.</p>
<div class="box">Najboljši čas: <b>ponedeljek, sreda in petek ob 19:00</b>. Po dveh tednih v statistiki (Nadzorna plošča za profesionalce) preverite, kdaj so sledilci najbolj aktivni, in čas prilagodite.</div>
<div class="k" style="margin-top:6mm">05</div><h2>Urnik <em>objav</em></h2>
<table><tr><th>Dan</th><th>#</th><th>Objava</th><th>Vrsta</th></tr>{urnik}</table>
<p>Danes (9. 12.) objavite 01–06 eno za drugo, Uvod zadnji. Reelsi so vmes, na dneve brez fotografije (poglavje 8). Po 23. 12.: ponedeljek fotografija ali karusel, sreda reel, petek reel ali fotografija.</p>
</section>

<section>
<div class="k">06</div><h2><em>Zgodbe</em> (stories)</h2>
<p>Zgodbe objavljajte vsak dan, surovo iz telefona – montaža ni potrebna. Predloge v mapi <i>3 Zgodbe/Predloge</i> so ozadja: odprite jih kot zgodbo in dodajte nalepko (anketa, vprašanja) ali fotografijo kot nalepko na prazno polje.</p>
<table><tr><th style="width:28mm">Dan</th><th>Zgodba</th></tr>{zgodbe}</table>
<div class="box"><b>Prosta mesta:</b> od 23. 12. vsak petek objavite predlogo »Še X od 10« (datoteka 05-prosta-mesta-10 pomeni vseh 10 prostih, -09 devet …). Pri vsaki novi stranki v programu prvih 10 uporabite naslednjo.</div>
<div class="k" style="margin-top:6mm">07</div><h2>Izpostavljene <em>zgodbe</em></h2>
<ol><li>Objavite zgodbo iz mape <i>4 Izpostavljene zgodbe/Vsebina</i> (npr. 1-1na1.jpg).</li>
<li>Na profilu tapnite <b>+ Novo</b> pod biom, izberite zgodbo in jo poimenujte: 1 na 1, Online, Skupine, Hrana, Drop.</li>
<li>Uredi izpostavljeno → Uredi naslovnico → slika z istim imenom iz mape <i>Naslovnice</i>.</li></ol>
<p>Kasneje v vsako dodajajte nove zgodbe na to temo. »Stranke« ustvarite šele, ko bodo prave zgodbe strank, z njihovim dovoljenjem.</p>
</section>

<section>
<div class="k">08</div><h2><em>Reelsi</em> (videi)</h2>
<p>Zmontirani videi so v urniku med fotografijami. V mapi objave (npr. <i>2 Objave/07 – četrtek 10. 12. – REEL Uvod</i>) sta naslovnica in opis, na Google Drivu tudi video.</p>
<table><tr><th>#</th><th>Reel</th><th>Dan</th><th>Video</th></tr>{videi}</table>
<p>Za naslednje snemanje so v mapi <i>5 Scenariji za nove reelse</i> ideje s kadri, napisi, naslovnico in opisom.</p>
<h3>Kako naložiti reel</h3>
<ol><li>Instagram → <b>+</b> → Reel → izberite video.</li>
<li>Glasba: iz Instagramove knjižnice (metal ali težak instrumental), glasnost pod govorom nizko.</li>
<li><b>Uredi naslovnico → Dodaj iz galerije</b> → naslovnica.jpg.</li>
<li>Prilepite opis iz OPIS.txt, dodajte lokacijo Maribor, vklopite <b>Deli tudi v vir</b>.</li></ol>
<div class="box">Format 9:16 (1080 × 1920). Akcija v prvi pol sekunde, brez uvoda. Napisi v sredini zaslona (zgoraj in spodaj jih prekrije Instagram). Pri prehrani nikoli tehtnica, grami ali kalorije na zaslonu.</div>
<div class="k" style="margin-top:6mm">09</div><h2>Sporočila <em>(DM)</em></h2>
<p>Vse ponudbe se končajo z »Napiši GOAT« (pri skupinah »SKUPINA«). Na vsako sporočilo odgovorite v eni uri. Cen ne pišemo – pogoji so po dogovoru na brezplačnem posvetu.</p>
{odg}
</section>

<section>
<div class="k">10</div><h2>Pravila <em>znamke</em></h2>
<div class="rule"><b>✕</b><span><b>Cen ne objavljamo nikjer</b> – ne v objavah, ne v zgodbah, ne v opisih. Vse je »po dogovoru«; na vprašanje o ceni odgovorite s predlogo.</span></div>
<div class="rule"><b>✕</b><span><b>TNT Gym ne omenjamo</b> – lokacija je samo Maribor.</span></div>
<div class="rule"><b>✕</b><span>V bio ne dajemo povezave na <b>hungrygoat.com</b>, ker domena ni naša. Povezavo dodamo, ko bo urejena prava domena.</span></div>
<div class="rule"><b>✕</b><span>Napis <b>»KingsBox«</b> na fotografijah ne sme biti viden (na objavah je že zabrisan).</span></div>
<div class="rule"><b>✕</b><span>Brez izmišljenih izjav strank. Zgodbe in rezultati samo resnični, s pisnim dovoljenjem.</span></div>
<div class="rule"><b>✓</b><span>Na vsaki fotografiji in posnetku se vidi <b>obraz ali vaja</b>, nikoli samo noge.</span></div>
<div class="rule"><b>✓</b><span>Prehrana vedno <b>z dlanjo in pestjo</b>, brez štetja kalorij.</span></div>
<div class="rule"><b>✓</b><span>Pred objavo 14 (Drop 02) preverite, da profil <b>@hungrygoat.clothing</b> obstaja.</span></div>
<div class="rule"><b>✓</b><span>Uporabniško ime je <b>@hungrygoat26</b> (hungrygoat je bil zaseden) – tako piše na vseh objavah in na spletni strani.</span></div>
<div class="k" style="margin-top:8mm">11</div><h2>Kaj <em>merimo</em></h2>
<p>Vsak ponedeljek v statistiki preverite: <b>sporočila z »GOAT«</b>, shranjevanja, deljenja, obiske profila in sledilce iz Maribora z okolico. Sporočila in novi posveti so pomembnejši od všečkov.</p>
<table><tr><th>Orientacijski cilj v 30 dneh</th><th>Vrednost</th></tr>
<tr><td>Sledilci iz Maribora z okolico</td><td>300</td></tr><tr><td>Sporočila z »GOAT«</td><td>15</td></tr>
<tr><td>Brezplačni posveti</td><td>5–8</td></tr><tr><td>Nove stranke</td><td>3–5</td></tr></table>
</section>
</body></html>"""

tmp = OUT / "_navodila.html"
tmp.write_text(DOC, encoding="utf-8")
with sync_playwright() as pw:
    exe = next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"), reverse=True)), None)
    b = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
    pg = b.new_page()
    pg.goto(tmp.as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(OUT / "NAVODILA – Instagram Hungry Goat.pdf"), format="A4", print_background=True,
           display_header_footer=True, header_template="<span></span>",
           footer_template="<div style='width:100%;font:8px Arial;color:#999;text-align:center'>Instagram @hungrygoat26 · <span class='pageNumber'></span></div>",
           margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"})
    b.close()
tmp.unlink()
print("✓ PDF")
