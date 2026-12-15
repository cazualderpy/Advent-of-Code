with open("input.txt") as text:
    zeilen = text.read().splitlines()

maxjoltage = []

for line in zeilen:
    current = [0,0]
    for index, value in enumerate(line):
        value = int(value)
        if current[0]< value and len(line)-1> index:
            current[0] = value
            current[1]=0
        elif current[1] < value:
            current[1] = value

    maxjoltage.append(10*current[0]+current[1])

   
print(sum(maxjoltage))




        


        



