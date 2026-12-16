RICHTUNGEN = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

with open("input.txt") as text:
    zeilen = text.read().splitlines()

rollen = set()
rollcounter = 0

for index,value in enumerate(zeilen):
    for i,v in enumerate(value):
        if v == "@":
            rollen.add((index,i))


geaendert = True
while geaendert:
    geaendert = False
    for r, c in list(rollen):
        counter = sum(1 for dr, dc in RICHTUNGEN if (r + dr, c + dc) in rollen)
        if counter < 4:
            rollcounter += 1
            rollen.remove((r, c))
            geaendert = True  


print(rollcounter)
                

        