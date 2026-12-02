with open("input.txt") as f:
    instructions = f.read().strip()        

word = "roygbv"
n = 0                                 
total = 0

for target in instructions:                 
    while True:                       
        n += 1                        
        if n == len(word):            
            n = 0
        total += 1
        if word[n] == target:
            break
print(total)