import math

with open("input.txt", "r") as f:
    zeilen = [line.split() for line in f]
    spalten = list(zip(*zeilen))

counter = 0
for spalte in spalten:
    if spalte[-1] == "*":
        counter += math.prod(int(x) for x in (spalte[:-1]))
    else:
        counter += sum(int(x) for x in (spalte[:-1]))


print(counter)