import math
counter = 0

with open("input.txt", "r") as f:
    zeilen = f.read().splitlines()

numbers = [""] * len(zeilen[0])
for r, zeile in enumerate(zeilen):
    for c, zeichen in enumerate(zeile):
        numbers[c]+=zeichen

numberqueue = []
for index,value in enumerate(numbers):
    if not numberqueue:
        operator = value[-1]
        numberqueue.append(int(value[:-1]))    
    elif value.strip() != "":
        numberqueue.append(int(value))
    if value.strip() == "" or index == len(numbers)-1:
        if operator == "*":
            counter += math.prod(numberqueue)
            numberqueue.clear()
        else:
            counter += sum(numberqueue)
            numberqueue.clear()

print(counter)









