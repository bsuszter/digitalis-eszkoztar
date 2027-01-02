# 🧮 Feltételek és operátorok

<div class="article-hero">
  <div>
    <span class="article-kicker">FLOWGORITHM · LOGIKAI KAPCSOLATOK</span>
    <h2>Kapcsolj össze több feltételt!</h2>
    <p>A döntés feltétele lehet egyetlen összehasonlítás, de akár több vizsgálatból is állhat. Az eredmény mindig igaz vagy hamis.</p>
  </div>
  <div class="article-hero__icon">🧮</div>
</div>

<div class="article-meta">
  <span>👀 kezdőknek</span>
  <span>⏱️ 5–8 perc</span>
  <span>🧠 összehasonlítás, ÉS és VAGY</span>
</div>

## 1. Összehasonlítások

Az elágazás rombuszában megadott feltétel nem változtatja meg a változó értékét: megvizsgálja, hogy az állítás igaz-e. Tegyük fel, hogy a **pont** változó értéke 15.

| Jel | Jelentés | Példa | Eredmény |
| --- | --- | --- | --- |
| `=` | egyenlő | `pont = 15` | igaz |
| `!=` | nem egyenlő | `pont != 15` | hamis |
| `<` | kisebb | `pont < 20` | igaz |
| `<=` | kisebb vagy egyenlő | `pont <= 10` | hamis |
| `>` | nagyobb | `pont > 15` | hamis |
| `>=` | nagyobb vagy egyenlő | `pont >= 15` | igaz |

!!! tip "Határértékek"
    A `pont > 15` és a `pont >= 15` nem ugyanaz: a második feltételben a 15 is elfogadható. A programozásban különösen figyelj a tartomány kezdetére és végére!

## 2. Két logikai kapcsolat

<figure class="tool-figure tool-figure--wide">
  <img src="../../../images/eszkoztar/flowgorithm/flowgorithm-es-vagy.svg" alt="ÉS esetén csak a két feltétel közös része igaz; VAGY esetén bármelyik feltétel teljesülése elegendő, és mindkettő teljesülése is elfogadható.">
  <figcaption>A kiemelt területek jelzik, hogy mikor igaz a teljes összetett feltétel.</figcaption>
</figure>

### ÉS (and)

A logikai ÉS eredménye csak akkor igaz, ha mindkét részfeltétel igaz.

Példa: a pontszám legalább 10 és kisebb 20-nál.

```text
pont >= 10 and pont < 20
```

A 10 és 19 közötti egész értékeknél igaz; 9 és 20 esetén hamis.

### VAGY (or)

A logikai VAGY eredménye akkor igaz, ha legalább az egyik részfeltétel igaz. Az is megfelelő, ha mindkettő igaz.

Példa: a nap sorszáma 6 (szombat) vagy 7 (vasárnap).

```text
nap = 6 or nap = 7
```

A 6-os vagy 7-es napnál igaz; 5 esetén hamis.

### Mind a négy lehetőség

| A feltétel | B feltétel | A and B | A or B |
| --- | --- | --- | --- |
| igaz | igaz | igaz | igaz |
| igaz | hamis | hamis | igaz |
| hamis | igaz | hamis | igaz |
| hamis | hamis | hamis | hamis |

## 3. Így add meg a Flowgorithmban

1. Hozz létre egy megfelelő típusú változót, és olvasd be az értékét.
2. Illessz be egy **Elágazás** (If) elemet.
3. A feltétel mezőbe írd az egész kifejezést, például `pont >= 10 and pont < 20`.
4. Az igaz és hamis ágba illeszd a különböző kiírásokat.
5. Futtasd a folyamatábrát több bemenettel, a határértékekkel is!

!!! warning "Gyakori hibák"
    Mindkét összehasonlításban szerepeljen a változó: `pont >= 10 and pont < 20`, ne `pont >= 10 and < 20`. Ne cseréld fel a `>` és `>=`, illetve a `<` és `<=` jeleket!

## 4. Próbáld ki!

- Igaz vagy hamis a `pont >= 10 and pont < 20` feltétel 9, 10, 19, 20 esetén?
- Igaz vagy hamis a `nap = 6 or nap = 7` feltétel 5, 6, 7 esetén?
- Milyen logikai kapcsolatot választanál, ha egy belépőjegy akkor kedvezményes, ha a látogató diák vagy nyugdíjas?

??? success "Megoldás"
    Pontszám: hamis, igaz, igaz, hamis. Nap: hamis, igaz, igaz. Kedvezmény: VAGY, hiszen az egyik feltétel teljesülése is elég.

<div class="related-grid">
  <a href="../elagazas/"><span class="related-icon">🔀</span><span class="related-text"><strong>Elágazás</strong><small>Igaz és hamis ág használata.</small></span></a>
  <a href="../tobb-elagazas/"><span class="related-icon">🧩</span><span class="related-text"><strong>Több elágazás</strong><small>Döntési lánc kialakítása több eredménnyel.</small></span></a>
</div>

<div class="back-link"><a href="../">← Vissza a Flowgorithm eszköztárhoz</a></div>

A használható operátorok teljes listája: [Flowgorithm – Operators](https://flowgorithm.org/documentation/operators.html).
