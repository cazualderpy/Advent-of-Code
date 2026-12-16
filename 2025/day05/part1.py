with open("input.txt") as text:
    zeilen = text.read().splitlines()

counter = 0
ranges = []
ids = []
for zeile in zeilen:
    if "-" in zeile:
        teile = tuple(int(part.strip()) for part in zeile.strip().split("-"))
        ranges.append(teile)
    elif zeile.strip():
        ids.append(int(zeile))

for id in ids:
    for left,right in ranges:
        if id >= left and id <= right:
            counter+=1
            break

print(counter)
