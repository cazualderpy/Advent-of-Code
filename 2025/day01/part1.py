with open("input.txt") as f:
    instructions = f.read().split()

position = 50
counter = 0
for instruction in instructions:
    vorzeichen = -1 if instruction[0] == "L" else 1
    position = (position + vorzeichen * int(instruction[1:])) % 100
    counter += position == 0

print(counter)
