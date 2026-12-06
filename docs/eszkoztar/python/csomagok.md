# 📦 Csomagok telepítése

<div class="py-intro">Colorama, Rich és egyéb kiegészítők</div>

## A terminálba írd, ne a .py fájlba!

A Colorama színes terminálszöveget tesz lehetővé. A VS Code termináljában futtasd:

```powershell
python -m pip install --user colorama
```

Ha a python helyett a py működik, használd azt. Virtuális környezetben hagyd el a --user kapcsolót.

## Ellenőrzés

```powershell
python -m pip show colorama
```

A csomagnak ugyanabban a Python-környezetben kell lennie, amelyet a VS Code futtatáskor használ.

!!! warning "Engedélyek"
    A --user nem igényel rendszerint rendszergazdai jogot, de az iskolai szabályzat, hálózat vagy Python-beállítás megakadályozhatja. Ilyenkor kérj segítséget.

A Rich és a Pygame is külső csomag. A Tkinter a hivatalos windowsos Python-telepítésben rendszerint megtalálható. Ellenőrzése: `python -m tkinter`.


[← Python-eszköztár](index.md)
