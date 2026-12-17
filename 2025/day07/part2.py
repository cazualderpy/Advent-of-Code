with open("input.txt", "r") as f:
    zeilen = [line.rstrip("\n") for line in f]


myDict = {zeilen[0].index("S"): 1}

for zeile in zeilen[1:]:
    neu = {}
    for index, anzahl in myDict.items():
        if zeile[index] == "^":
            neu[index - 1] = neu.get(index - 1, 0) + anzahl
            neu[index + 1] = neu.get(index + 1, 0) + anzahl
        else:
            neu[index] = neu.get(index, 0) + anzahl
    myDict = neu

print(sum(myDict.values()))
