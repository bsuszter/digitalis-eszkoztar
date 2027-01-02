# Újrafelhasználható mini tudáspróbák

Az `docs/assets/mini-teszt/index.html` közös, statikus mini tesztmotor. A kérdések külön JSON-fájlban vannak a `docs/assets/mini-teszt/banks/` mappában. Nem SCORM, nem pontoz, nem tárol válaszokat, nem kér nevet. Minden hibás válaszhoz rávezető visszajelzést, a helyes válaszhoz magyarázatot jelenít meg. A tanuló az utolsó kérdés után bármikor újrakezdheti.

## Új kérdéscsoport

A bank fájlneve legyen kisbetűs, ékezet nélküli, kötőjeles azonosító, például `iranytu-03.json`. A szerkezet:

```json
{
  "version": 1,
  "sections": {
    "pelda": {
      "title": "Egy témakör",
      "questions": [
        {
          "id": "egyedi-kerdes",
          "prompt": "Melyik válasz helyes?",
          "options": [
            {"label": "Hibás", "hint": "Gondold át a szabályt!"},
            {"label": "Helyes"}
          ],
          "correct": 1,
          "explanation": "Ezért helyes ez a válasz."
        }
      ]
    }
  }
}
```

- A `correct` nullától induló sorszám: a fenti példában a második válasz.
- Kérdésenként 2–6 válaszlehetőség, csak egy helyes.
- A hibás lehetőségekhez egyedi `hint` legyen, amely segít, de lehetőleg nem árulja el a megoldást.
- Az azonosítók egy bankon belül legyenek egyediek.
- A megjelenítés egyszerű szöveges mezőket használ, nem HTML-t. Ne tegyél személyes adatot a kérdésbankokba.

## Beágyazás és Moodle

A weben egy relatív hivatkozás használható az adott tanulói oldal mélységének megfelelően. Moodle-ban mindig teljes URL:

```html
<iframe src="https://bsuszter.github.io/digitalis-eszkoztar/assets/mini-teszt/index.html?quiz=iranytu-03&amp;section=tartomanyok" title="Tudáspróba – Főirányok" width="100%" height="410" style="display:block;width:100%;height:410px;border:0" loading="lazy"></iframe>
<p><a href="https://bsuszter.github.io/digitalis-eszkoztar/assets/mini-teszt/index.html?quiz=iranytu-03&amp;section=tartomanyok" target="_blank" rel="noopener noreferrer">Megnyitás külön lapon</a></p>
```

Az iframe címében a `quiz` a bank fájlneve .json nélkül, a `section` a kérdéscsoport azonosítója. A tartalmi oldalról az iframe megnyitása külön lapon is legyen elérhető. Méretezd a keretet a kérdések hosszához, és ellenőrizd keskeny képernyőn is. A Moodle-exportáláskor a relatív linket a megszokott szkripttel kell abszolút URL-lé alakítani.

Ellenőrzés: `python scripts/check_mini_teszt.py` és a tananyag exportellenőrzője.
