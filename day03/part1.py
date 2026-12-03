with open("input.txt") as f:
    forest = [(line) for line in f.read().split()]


trees = set()

for zeilen_idx, zeile in enumerate(forest):
    for spalten_idx, zeichen in enumerate(zeile):
        if zeichen == "#":
            trees.add((zeilen_idx,spalten_idx))

counter_rows= len(forest)
counter_columns = len(forest[0])
counter = 0
for r,c in trees:
    k_grenze = min(counter_rows - r, counter_columns - c)
    for k in range(1,k_grenze):
        if (r + k,c) in trees and (r + k, c +k) in trees and (r, c +k) in trees:
            counter +=1

print(counter)


