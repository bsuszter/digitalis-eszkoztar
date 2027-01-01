# 🌡️ Szenzorok lekérdezése

A **Bemenet** kategóriában olyan blokkok vannak, amelyek a micro:bit érzékelőinek aktuális értékét adják vissza.

<figure class="tool-figure tool-figure--wide"><img src="../../../images/microbit/07-szenzorok.webp" alt="Gyorsulás-, fényerő-, iránytű- és hőmérséklet-lekérdező blokkok"></figure>

A legfontosabb lekérdezések:

- **gyorsulás** – megadja, mekkora gyorsulás éri a micro:bitet a választott tengelyen;
- **fényerősség** – megadja, mennyi fény éri a LED-mátrixot;
- **iránytű iránya** – megadja az eszköz irányát fokban;
- **hőmérséklet** – a processzor által érzékelt hőmérsékletet adja vissza °C-ban.

!!! tip "Szimulátor"
    A MakeCode szimulátorában több bemeneti érték gyorsan változtatható. Ez különösen hasznos teszteléskor.

## Iránytű

A magnetométer segítségével a micro:bit az irányt 0 és 359 fok közötti egész számmal adja meg. A mágneses észak 0°, kelet 90°, dél 180°, nyugat 270°. A skála teljes kör után újra 0°-nál kezdődik.

A valódi eszköz az első használatkor kalibrálást kérhet; kövesd a kijelzőn megjelenő utasításokat. A környező mágnesek és nagy fémtárgyak befolyásolják a mérést. A szimulátorban az iránytű vezérlőjével változtatható az érték.

- [🧭 Iránytűlabor](../iranytulabor/)
- [A MakeCode hivatalos iránytűblokkja ↗](https://makecode.microbit.org/reference/input/compass-heading){ target="_blank" rel="noopener" }

[← Vissza a micro:bit eszköztárhoz](../)
