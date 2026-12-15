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

for r,c in rollen:
    counter = 0
    for dr,dc in RICHTUNGEN:
        if (r + dr, c + dc) in rollen:
            counter +=1
    if counter < 4:
        rollcounter +=1

print(rollcounter)
                

        