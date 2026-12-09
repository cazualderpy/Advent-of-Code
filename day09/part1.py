with open("input.txt") as f:
    grid = [list(line) for line in f.read().splitlines()]

höhe = len(grid)
breite = len(grid[0])
changed = True

FORMEN = {
    "|": {"oben", "unten"},
    "-": {"links", "rechts"},
    "F": {"rechts", "unten"},
    "7":{"links", "unten"} ,
    "L":{"rechts", "oben"} ,
    "J":{"links", "oben"} 
}
SEITEN = {
    "oben": (-1, 0, "|7F"),
    "unten":  (+1, 0, "|LJ"),
    "links":  (0,-1,"-LF"),
    "rechts": (0,+1,"-J7")
}


while changed:
    changed = False
    for y, row in enumerate(grid):
        for x, value in enumerate(row):
            if value == ".":
                muss, verboten = set(), set()
                for seite, (dy, dx, zeigt) in SEITEN.items():
                    ny, nx = y + dy, x + dx
                    if not (0 <= ny < höhe and 0 <= nx < breite):
                        verboten.add(seite)
                        continue
                    nachbar = grid[ny][nx]
                    if nachbar == "#":
                        verboten.add(seite)
                    elif nachbar in zeigt:
                        muss.add(seite)
                    elif nachbar == ".":
                        pass
                    else:
                        verboten.add(seite)

                kandidaten = []
                for zeichen, seiten in FORMEN.items():
                    hat_alle_muss = muss <= seiten
                    hat_verbotene = verboten & seiten
                    if hat_alle_muss and not hat_verbotene:
                        kandidaten.append(zeichen)

                if len(kandidaten) == 1:
                    grid[y][x] = kandidaten[0]
                    changed = True

KOSTEN = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
summe = 0
for y, row in enumerate(grid):
    for x, value in enumerate(row):
        if value in KOSTEN:
            summe += KOSTEN[value] * (1 + y + 1000 * x)

print(summe)
