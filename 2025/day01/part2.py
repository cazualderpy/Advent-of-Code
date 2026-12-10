with open("input.txt") as f:
    instructions = [(line) for line in f.read().split()]

position = 50
counter = 0
for instruction in instructions:
    richtung = instruction[0]
    anzahl = int(instruction[1:])
    if richtung == "L":
        gespiegelt = (100 - position) % 100
        counter += (gespiegelt + anzahl) // 100
        position -= anzahl
    else:
        position += anzahl
        if position > 99:
            counter += position //100
    position %= 100
    

print(counter)
