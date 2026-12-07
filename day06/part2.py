from collections import defaultdict

with open("input.txt") as f:
    zeilen = f.read().splitlines()

nachbarn = defaultdict(set)  
for zeile in zeilen:
    licht, rest = zeile.split("-")
    for nachbar in rest.split(","):
        nachbarn[licht].add(nachbar)
        nachbarn[nachbar].add(licht)

