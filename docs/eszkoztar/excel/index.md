# <img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-ikon.svg" alt="" width="36" height="36" style="width:36px;height:36px;vertical-align:middle;object-fit:contain"> Microsoft Excel – adatok és számítások

<div class="toolkit-hero"><div class="toolkit-hero__content"><span class="toolkit-eyebrow">TÁBLÁZATKEZELÉS</span><h2>Adattisztítás és számítások az asztali Excelben</h2><p>Az itt bemutatott műveleteket bármilyen táblázatos adatgyűjtésnél használhatod. A képek egy fiktív adatsoron mutatják a lépéseket.</p></div><div class="toolkit-hero__icon" style="background:#e2f1e8"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-ikon.svg" alt="" width="54" height="54" style="width:54px;height:54px;vertical-align:middle;object-fit:contain"></div></div>

<div style="border:1px solid #d8e5ec;border-radius:12px;padding:12px 16px;margin:16px 0"><strong>Ugrás a művelethez</strong><p style="margin:8px 0 0"><strong>Adatok előkészítése:</strong> <a href="#nyers">Nyers adatok</a> · <a href="#mentes">Mentés</a> · <a href="#oszlop-torles">Oszlopok</a> · <a href="#fejlec">Fejlécek</a> · <a href="#szam">Számmá alakítás</a> · <a href="#eredmeny">Tisztított adatok</a> · <a href="#normal-tartomany">Normál tartomány</a></p><p style="margin:8px 0 0"><strong>Számítás és formázás:</strong> <a href="#munkalap">Munkalapok</a> · <a href="#fuggvenyek">Alapfüggvények</a> · <a href="#cellaformazas">Cellaformázás</a> · <a href="#darabha">DARABHA</a> · <a href="#hivatkozas">Cellahivatkozások</a> · <a href="#kepletmodell">Bemenet és képlet</a></p><p style="margin:8px 0 0"><strong>Diagramok:</strong> <a href="#diagram-beszuras">Beszúrás</a> · <a href="#diagram-feliratok">Feliratok és formázás</a> · <a href="#diagram-athelyezese">Áthelyezés</a></p></div>

<h2 id="nyers">Nyers adatok áttekintése</h2>

Az első sor általában az oszlopok fejléce, minden további sor egy rekord (például egy kérdőívválasz). A Forms rendszermezői nem azonosak a kérdések válaszaival.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-01-nyers-adatok.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-01-nyers-adatok.png" alt="Nyers, űrlapból exportált táblázat" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Nyers, űrlapból exportált táblázat</figcaption></figure>

<h2 id="mentes">Mentés másként</h2>

Nyisd meg asztali Excelben a nyers fájlt. Válaszd a Fájl → Mentés másként (vagy Másolat mentése) parancsot; adj meg új fájlnevet, válassz mappát és XLSX formátumot. Ellenőrizd az új nevet, így az eredeti fájl változatlanul megmarad.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-02-mentes-maskent.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-02-mentes-maskent.png" alt="A munkapéldány mentése más néven" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">A munkapéldány mentése más néven</figcaption></figure>

<h2 id="oszlop-torles">Oszlop kijelölése és törlése</h2>

Kattints az oszlop betűjére. Szomszédos oszlopokat húzással vagy Shift segítségével jelölhetsz ki. Ellenőrizd a fejléceket, majd jobb kattintás → Törlés. A Delete billentyű csak a cellák tartalmát üríti, nem törli az oszlopot.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-03-oszlop-kijelolese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-03-oszlop-kijelolese.png" alt="Oszlopok kijelölése" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Oszlopok kijelölése</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-04-oszlop-torlese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-04-oszlop-torlese.png" alt="Kijelölt oszlopok törlése" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Kijelölt oszlopok törlése</figcaption></figure>

<h2 id="fejlec">Fejléc átnevezése</h2>

Kattints az első sor megfelelő cellájába, és írd be az új rövid nevet. Legyen egyértelmű, mit jelent az oszlop, és szükség esetén tüntesd fel a mértékegységet is.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-05-fejlec-atnevezese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-05-fejlec-atnevezese.png" alt="A hosszú kérdés rövid fejléccé alakítása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">A hosszú kérdés rövid fejléccé alakítása</figcaption></figure>

<h2 id="szam">Szövegként tárolt számok</h2>

A szövegként tárolt szám megzavarhatja a számításokat. Jelöld ki az érintett cellákat a fejléc nélkül. A zöld háromszög melletti figyelmeztető ikon menüjében válaszd a Számmá alakítás parancsot, ha elérhető. A már valódi számokat nem kell átalakítani. Ha nincs ikon, de az érték szöveg, kérj segítséget. Az általános vagy szám cellaformátum önmagában nem alakítja át a meglévő szöveget.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-06-szovegkent-tarolt-szam.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-06-szovegkent-tarolt-szam.png" alt="A szövegként tárolt számhoz kapcsolódó figyelmeztetés és átalakítás" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">A szövegként tárolt számhoz kapcsolódó figyelmeztetés és átalakítás</figcaption></figure>

<h2 id="eredmeny">A megtisztított táblázat</h2>

Ellenőrizd, hogy a szükséges oszlopok megmaradtak, a fejléc rövid és a számadatok valódi számként szerepelnek. Az eredeti válaszokat ne találd ki újra: hibás vagy hiányzó adatoknál egyeztess. Mentsd el a munkapéldányt.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-08-tisztitott-adatok.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-08-tisztitott-adatok.png" alt="A megtisztított táblázat mintája" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">A megtisztított táblázat mintája</figcaption></figure>

## Gyakorlófájl

<a href="https://bsuszter.github.io/digitalis-eszkoztar/letoltesek/balprojekt/balprojekt_mintaadatok.xlsx">balprojekt_mintaadatok.xlsx</a> – 40 fiktív kérdőívválasz. A táblázat nem tényleges piackutatási eredmény.


<h2 id="normal-tartomany">Excel-táblázat átalakítása normál tartománnyá</h2>

Az Excel-táblázatok automatikusan bővülhetnek, és oszlopnevekkel is hivatkozhatunk rájuk. A normál tartományban a konkrét cellacímeket látjuk, például <code>D2:D41</code>. Most ezt a hivatkozási módot gyakoroljuk. Kattints az adatok egyik cellájába. **Ha nem jelenik meg a Táblázattervezés fül, nincs teendőd: már normál tartományban dolgozol.** Csak ha a fül megjelenik, válaszd a Táblázattervezés → Átalakítás tartománnyá parancsot, majd erősítsd meg. Nem kell a normál tartományt előbb Excel-táblázattá alakítani. Az adatok nem vesznek el.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-13-atalakitas-tablazatta.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-13-atalakitas-tablazatta.png" alt="Excel-táblázat esetén a Táblázattervezés fülön található az Átalakítás tartománnyá parancs." style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Excel-táblázat esetén a Táblázattervezés fülön található az Átalakítás tartománnyá parancs.</figcaption></figure>

<h2 id="munkalap">Munkalap létrehozása és átnevezése</h2>

Az alsó munkalapfülek melletti + jelre kattintva hozz létre új munkalapot. A fül nevére kattints duplán (vagy jobb kattintás → Átnevezés), írd be a nevet, és nyomj Entert.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-08-uj-munkalap.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-08-uj-munkalap.png" alt="Új munkalap létrehozása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Új munkalap létrehozása</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-09-munkalap-atnevezese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-09-munkalap-atnevezese.png" alt="Munkalap átnevezése" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Munkalap átnevezése</figcaption></figure>

<h2 id="fuggvenyek">Függvények és másik munkalap tartományának kijelölése</h2>

A képlet egyenlőségjellel kezdődik, ezt követi a függvény neve és zárójelben a bemenet. Például <code>=DARAB(Adatok!A2:A41)</code>. Az Adatok! a munkalap neve, A2:A41 a cellatartomány. A saját fájlodban a címet mindig a tényleges tartomány szerint válaszd ki. A függvénynév begépelése után kattints a megfelelő munkalapra, jelöld ki a cellákat, zárd be a zárójelet, nyomj Entert. Az eredménycellát kijelölve a szerkesztőlécen megnézheted a képletet.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-10-fuggveny.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-10-fuggveny.png" alt="Függvény beírása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Függvény beírása</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-11-tartomany-kijelolese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-11-tartomany-kijelolese.png" alt="Tartomány kijelölése másik munkalapon" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Tartomány kijelölése másik munkalapon</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-12-fuggveny-eredmenye.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-12-fuggveny-eredmenye.png" alt="A képlet és eredménye" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">A képlet és eredménye</figcaption></figure>

<img src="https://bsuszter.github.io/digitalis-eszkoztar/images/balprojekt/alapfuggvenyek.svg" alt="Öt alapfüggvény szemléltetése" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy">

<h2 id="cellaformazas">Cellaformázás</h2>

Az oszlop szélességét a fejlécek közötti határvonal húzásával állíthatod be. Dupla kattintással automatikusan a tartalomhoz igazíthatod. A Kezdőlap lapon a Betűtípus csoportban állíthatod be a betűstílust, kitöltőszínt és szegélyeket (jelöld ki a formázandó cellákat). A Szám csoportban válassz pénznemet vagy számformátumot, és a tizedesjegy-növelő/csökkentő gombokkal állítsd be a megjelenített pontosságot. A megjelenítés kerekítése nem módosítja a tárolt számot.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-15-penznem.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-15-penznem.png" alt="Pénznemformátum beállítása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Pénznemformátum beállítása</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-16-tizedesjegyek.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-16-tizedesjegyek.png" alt="Tizedesjegyek számának módosítása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Tizedesjegyek számának módosítása</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-17-cellaformazas.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-17-cellaformazas.png" alt="Cellaszegélyek beállítása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Cellaszegélyek beállítása</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-18-kesz-osszefoglalas.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-18-kesz-osszefoglalas.png" alt="Formázott összegző munkalap" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Formázott összegző munkalap</figcaption></figure>


<h2 id="darabha">DARABHA – feltétel alapján számolás</h2>

A DARABHA függvénynek két bemenete van: a keresési tartomány és a feltétel. A feltételt célszerű egy cellára hivatkozva megadni. Példa: <code>=DARABHA(Adatok!$C$2:$C$41;D2)</code>. Ekkor a függvény a C2:C41 tartományban keresi a D2 cellában szereplő értéket. A saját adatok tényleges tartományát használd.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-19-darabha.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-19-darabha.png" alt="DARABHA függvény a szerkesztőlécen" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">DARABHA függvény a szerkesztőlécen</figcaption></figure>

<h2 id="hivatkozas">Relatív és abszolút cellahivatkozás</h2>

A relatív hivatkozás (D2) másoláskor elmozdul; a teljesen rögzített hivatkozás ($C$2:$C$41) változatlan marad. A képlet szerkesztésekor az F4 billentyűvel válthatsz a hivatkozási módok között; laptopon lehet, hogy Fn+F4 szükséges. A jobb alsó kitöltőjel lehúzásával másold a képletet. Normál cellatartományban dolgozz, ne Excel-táblázatban.

<img src="https://bsuszter.github.io/digitalis-eszkoztar/images/balprojekt/darabha-hivatkozas.svg" alt="A DARABHA képlet három egymás alatti sorban." style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy">

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-20-kepletmasolas.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-20-kepletmasolas.png" alt="Képlet másolása a kitöltőjellel" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Képlet másolása a kitöltőjellel</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-21-gyakorisag.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-21-gyakorisag.png" alt="Két példatáblázat a gyakorisági összesítésre" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Két példatáblázat a gyakorisági összesítésre</figcaption></figure>

A mintán szereplő számok a mintafájlból származnak. Saját adatokkal más eredményt kapsz; a számokat mindig képlet számítsa ki.


<h2 id="diagram-beszuras">Diagram beszúrása</h2>

Jelöld ki a kategórianeveket és az értékeket, a fejlécekkel együtt, de az összesítő sor nélkül. A Beszúrás menüszalagon válassz diagramtípust: összehasonlításhoz oszlopot vagy sávot, egy egész részeinek megjelenítéséhez kördiagramot. Válaszd a kétdimenziós típust, így könnyebben leolvashatók az értékek.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-22-diagram-adatok.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-22-diagram-adatok.png" alt="Diagram adattartományának kijelölése" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Diagram adattartományának kijelölése</figcaption></figure>

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-23-diagram-beszuras.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-23-diagram-beszuras.png" alt="Diagramtípus kiválasztása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Diagramtípus kiválasztása</figcaption></figure>

<h2 id="diagram-feliratok">Diagramcím, adatfeliratok és formázás</h2>

Kattints a diagram címére, és írd át. A kijelölt diagram mellett a + jellel, vagy a Diagramtervezés → Diagram-összetevő hozzáadása menüben jelenítsd meg az adatfeliratokat. A kördiagramon az adatfeliratok egyikére jobb kattintással válaszd az Adatfeliratok formázása parancsot; a feliratbeállításoknál jelöld be a Százalékot és szükség szerint töröld az Érték jelölését. A jelmagyarázat vagy a kategórianév segít az egyes szeletek megkülönböztetésében. Méretezd és helyezd el a diagramot úgy, hogy a teljes cím és minden felirat olvasható legyen.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-24-adatfeliratok.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-24-adatfeliratok.png" alt="Adatfeliratok bekapcsolása" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Adatfeliratok bekapcsolása</figcaption></figure>

<h2 id="diagram-athelyezese">Diagram áthelyezése másik munkalapra</h2>

Hozd létre a célmunkalapot. Kattints a diagramra, majd a Diagramtervezés → Diagram áthelyezése parancsra (a diagram területén a helyi menüből is elérhető). Az Objektumként beállítással válaszd ki a célmunkalapot; az Új lap külön diagramlapot készít. A diagram továbbra is az eredeti adatokat használja.

<figure style="margin:14px 0;padding:10px;border:1px solid #d8e5ec;border-radius:12px;background:#fff"><a href="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-25-diagram-athelyezese.png"><img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-25-diagram-athelyezese.png" alt="Diagram áthelyezése munkalapra" style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy"></a><figcaption style="text-align:center;font-size:.9em">Diagram áthelyezése munkalapra</figcaption></figure>


<h2 id="kepletmodell">Bemeneti adatok és számított értékek</h2>

A képletek egyenlőségjellel kezdődnek. Szorzáshoz csillagot (*), kivonáshoz mínuszjelet (-) használunk. Ha egy cellába például <code>=B4*C4</code> kerül, az Excel a két cella aktuális értékét szorozza össze. A cellahivatkozások miatt az eredmény változik, ha B4 vagy C4 tartalmát módosítod. A SZUM függvény több cella értékét összeadja.

<div style="display:flex;flex-wrap:wrap;gap:12px;margin:12px 0"><div style="flex:1 1 200px;color:#263746;padding:12px;border:1px solid #8abb72;border-radius:8px;background:#d9efca"><strong>🟩 Zöld = bemeneti adat</strong><p style="margin:5px 0 0;color:#263746">Ide számokat írunk, és a tervezés közben szabadon változtatjuk őket.</p></div><div style="flex:1 1 200px;color:#263746;padding:12px;border:1px solid #d4946e;border-radius:8px;background:#f7d8c3"><strong>🟧 Barack = számított eredmény</strong><p style="margin:5px 0 0;color:#263746">Ide csak képlet kerül. A képlet elkészítése után ezt a cellát nem írjuk át, nem töröljük és nem helyettesítjük számmal.</p></div></div>

<img src="https://bsuszter.github.io/digitalis-eszkoztar/images/excel/excel-27-koltsegvetes.png" alt="Bemeneti adatok beírása után a képletek automatikusan eredményt adnak." style="display:block;width:100%;max-width:680px;height:auto;margin:14px auto" loading="lazy">

A színezés csak vizuális jelölés, önmagában nem zárolja a cellákat. A zöld cellák számokat tartalmaznak, a barack cellákat képletekkel töltjük ki, és a kísérletezéskor nem írjuk felül. A szerkesztőlécen ellenőrizheted, hogy egy eredménycellában valóban képlet van-e.
