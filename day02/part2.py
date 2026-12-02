from collections import defaultdict

with open("input.txt") as f:
    instructions = f.read().strip()

counter = defaultdict(int)
for num in instructions:
    counter[num] +=1

word = "roygbv"
n = 0
total = 0

for _ in range(len(instructions)):
    for k in range(6):
        candidate = word[(n - k) % 6]
        if counter[candidate] > 0:
            counter[candidate] -= 1
            total += 6 - k
            n = (n - k) % 6
            break

print(total)


