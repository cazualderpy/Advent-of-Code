with open("input.txt") as f:
    zeilen = f.read().splitlines()


bekannt = {}
while True:
    vorher = len(bekannt)
    for zeile in zeilen:
        match zeile.split():
            case [name, "is", "at", coords]:
                x, y = map(int, coords.split(","))
                bekannt[name] = (x, y)
            case [name, "is", "between", a, "and", b]:
                if a in bekannt and b in bekannt:
                    ax, ay = bekannt[a]
                    bx, by = bekannt[b]
                    assert (ax + bx) % 2 == 0 and (ay + by) % 2 == 0, zeile
                    bekannt[name] = ((ax + bx) // 2, (ay + by) // 2)
            case [name, "is", offset, "from", ref]:
                offsetx, offsety = map(int, offset.split(","))
                if ref in bekannt:
                    refx, refy = bekannt[ref]
                    bekannt[name] =(refx+offsetx,refy+offsety)
    if "SHOVEL" in bekannt or len(bekannt) == vorher:
        break

x, y = bekannt["SHOVEL"]
print(f"{x},{y}")