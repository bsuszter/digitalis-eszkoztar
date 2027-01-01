# 🔀 Több elágazás egymásba ágyazása

<div class="article-hero">
  <div>
    <span class="article-kicker">FLOWGORITHM · DÖNTÉSEK</span>
    <h2>Ha nem az első, akkor vizsgáld a következőt!</h2>
    <p>Ha kettőnél több lehetséges eredményünk van, gyakran több egymásba ágyazott <strong>elágazásból</strong> építünk döntési láncot.</p>
  </div>
  <div class="article-hero__icon">🔀</div>
</div>

<div class="article-meta">
  <span>👀 kezdőknek</span>
  <span>⏱️ 5–7 perc</span>
  <span>🧠 egymás utáni feltételek</span>
</div>

<div class="article-intro">
  <strong>Mire jó?</strong>
  <span>Ha csak egyetlen eredményt szeretnél megjeleníteni, vizsgáld meg sorban a feltételeket, és a következő vizsgálatra csak akkor térj át, ha az előző hamis volt.</span>
</div>

## 1. Gondolkodjunk három lehetőségben!

Kérjünk be egy egész számot. Két választásunk van: 1 esetén Alma, 2 esetén Körte, bármely más egész szám esetén Más választás legyen a kimenet.

<figure class="tool-figure tool-figure--wide">
  <img src="../../../images/eszkoztar/flowgorithm/flowgorithm-tobb-elagazas.svg" alt="Ha a valasz egy, Alma; ha az első feltétel hamis, új feltétel vizsgálja, hogy valasz egyenlő kettővel. Igaz esetben Körte, hamis esetben Más választás. A három ág közös folytatásba torkollik.">
  <figcaption>Egyetlen adat, legfeljebb két vizsgálat és pontosan egy kimenet. Az ábra a döntési részletet szemlélteti.</figcaption>
</figure>

## 2. Így készítheted el a Flowgorithmban

1. Hozz létre egy **valasz** nevű, egész típusú változót a Deklarálás elemmel!
2. Olvasd be az értékét!
3. Szúrj be egy Elágazás (If) elemet. A feltétele legyen `valasz = 1`.
4. Az igaz ágon jelenítsd meg a `"Alma"` szöveget.
5. A **hamis ágban** kattints arra a vonalra, ahová új utasítást szeretnél beszúrni, és válassz még egy Elágazás elemet!
6. Ebben a második elágazásban a feltétel legyen `valasz = 2`. Az igaz ágban add meg a `"Körte"`, a hamis ágban a `"Más választás"` kiírást.

!!! tip "Miért a hamis ágba?"
    Ha az első feltétel igaz, már megvan az eredmény. Csak akkor kell újabb lehetőséget vizsgálnod, ha az előző feltétel nem teljesült.

## 3. Futtasd különböző adatokkal!

| Bemenet | Első feltétel | Második feltétel | Kimenet |
| --- | --- | --- | --- |
| 1 | igaz | nem vizsgáljuk | Alma |
| 2 | hamis | igaz | Körte |
| 5 | hamis | hamis | Más választás |

Próbáld meg a programot tovább bővíteni úgy, hogy 3 esetén Szilva legyen a kimenet! Gondold végig, melyik hamis ágra van szükség egy újabb döntéshez.

!!! warning "Független vagy egymásba ágyazott döntések?"
    Ha több független elágazást teszel egymás után, a program mindegyik feltételt megvizsgálhatja. Ha viszont egymást kizáró lehetőségek közül pontosan egyet szeretnél választani, célszerű egy döntési láncot használni.

<div class="check-panel">
  <label><input type="checkbox"><span>Az újabb feltételt az előző hamis ágában helyeztem el.</span></label>
  <label><input type="checkbox"><span>Mindhárom lehetőséget kipróbáltam.</span></label>
  <label><input type="checkbox"><span>Egy bemenetből csak egy eredmény születik.</span></label>
</div>

!!! note "A jelölések nem mentődnek"
    A pipák csak ezen az oldalon látszanak. Az oldal bezárása után nem maradnak meg.

<div class="related-grid">
  <a href="../elagazas/">
    <span class="related-icon">🔀</span>
    <span class="related-text"><strong>Elágazás</strong><small>Ha még nem ismered az igaz és a hamis ágat.</small></span>
  </a>
  <a href="../beolvasas/">
    <span class="related-icon">⌨️</span>
    <span class="related-text"><strong>Beolvasás</strong><small>Hogyan adj meg tesztadatot a programnak?</small></span>
  </a>
</div>

<div class="back-link"><a href="../">← Vissza a Flowgorithm eszköztárhoz</a></div>
