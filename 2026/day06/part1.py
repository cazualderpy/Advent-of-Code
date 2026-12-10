from collections import defaultdict

with open("input.txt") as f:
    zeilen = f.read().splitlines()

nachbarn = defaultdict(set)  
for zeile in zeilen:
    licht, rest = zeile.split("-")
    for nachbar in rest.split(","):
        nachbarn[licht].add(nachbar)
        nachbarn[nachbar].add(licht)

while len(nachbarn) > 1: 
    entfernen = set()
    for licht, nb in nachbarn.items():
        if len(nb) < 4:
            entfernen.add(licht)
    for licht in entfernen:
        del nachbarn[licht]              
    for nb in nachbarn.values():
        nb -= entfernen             

print(nachbarn)  




