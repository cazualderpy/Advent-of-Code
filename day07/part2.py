from sympy import Symbol, linsolve

with open("input.txt") as f:
    zeilen = f.read().splitlines()

symbole = {}  # (name, achse) -> Symbol


def s(name, achse):
    if (name, achse) not in symbole:
        symbole[name, achse] = Symbol(f"{name}_{achse}")
    return symbole[name, achse]


# Jede Zeile wird pro Achse zu einer Gleichung der Form "ausdruck == 0"
gleichungen = {"x": [], "y": []}
for zeile in zeilen:
    match zeile.split():
        case [name, "is", "at", coords]:
            for achse, wert in zip("xy", map(int, coords.split(","))):
                gleichungen[achse].append(s(name, achse) - wert)
        case [name, "is", "between", a, "and", b]:
            for achse in "xy":
                gleichungen[achse].append(2 * s(name, achse) - s(a, achse) - s(b, achse))
        case [name, "is", offset, "from", ref]:
            for achse, d in zip("xy", map(int, offset.split(","))):
                gleichungen[achse].append(s(name, achse) - s(ref, achse) - d)
        case _:
            raise ValueError(zeile)

ergebnis = []
for achse in "xy":
    unbekannte = [sym for (_, ach), sym in symbole.items() if ach == achse]
    (loesung,) = linsolve(gleichungen[achse], unbekannte)
    wert = loesung[unbekannte.index(s("X", achse))]
    assert wert.is_Integer, wert  # X muss eindeutig und ganzzahlig sein
    ergebnis.append(wert)

print(f"{ergebnis[0]},{ergebnis[1]}")
