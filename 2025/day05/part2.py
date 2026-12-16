counter = 0
ranges = []

with open("input.txt") as text:
    zeilen = text.read().splitlines()

for zeile in zeilen:
    if "-" in zeile:
        teile = tuple(int(part.strip()) for part in zeile.strip().split("-"))
        ranges.append(teile)

ranges.sort()
alt_right = -1

for left,right in ranges:
    if right < alt_right:
            continue
    counter += right-left +1
    if alt_right >= left:
        counter -= alt_right - left +1
    alt_right = right


print(counter)
