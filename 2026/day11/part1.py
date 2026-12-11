with open("input.txt") as f:
    zeilen = f.read().splitlines()


def run(start):
    acc = start
    for zeile in zeilen:
        teile = zeile.split()
        if len(teile)==9:
            y = int(teile[8])
            var = teile[7]
            if not (var == "<" and acc < y or var == ">" and acc > y):
                continue
        if teile[3] == "+":
            acc += int(teile[4])
        elif teile[3] == "-": 
            acc = int(teile[2])-acc
    return acc
       

print(run(2026))
