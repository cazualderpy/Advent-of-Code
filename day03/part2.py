with open("input.txt") as f:
    forest = [(line) for line in f.read().split()]


trees = set()

for zeilen_idx, zeile in enumerate(forest):
    for spalten_idx, zeichen in enumerate(zeile):
        if zeichen == "#":
            trees.add((zeilen_idx,spalten_idx))


counter = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr, dc = r2 - r1, c2 - c1
        ecke3 = (r1 + dc, c1 - dr)   
        ecke4 = (r2 + dc, c2 - dr)   
        if ecke3 in trees and ecke4 in trees:
            counter += 1

print(counter // 4)