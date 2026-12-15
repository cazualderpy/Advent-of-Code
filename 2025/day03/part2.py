with open("input.txt") as text:
    zeilen = text.read().splitlines()

maxjoltage = []
for line in zeilen:
    current = []
    for index, value in enumerate(line):
        value = int(value)
        numberadded = False

        for i,v in enumerate(current):

            if value > v and len(line) - index >= 12 - i:
                current[i]=value
                del current[i+1:]
                numberadded = True

        if numberadded == False and len(current) < 12:
            current.append(value)

    maxjoltage.append(int("".join(map(str, current))))            

print(sum(maxjoltage))



     

   
print(sum(maxjoltage))




        


        



