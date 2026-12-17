with open("input.txt", "r") as f:
    zeilen = [line.rstrip("\n") for line in f]

counter = 0
mySet = set()

for zeile in zeilen:
    for index,value in enumerate(zeile):
        if value == "S":
            mySet.add(index)
        elif value == "^" and index in mySet:
            mySet.add(index-1)
            mySet.add(index+1)
            counter +=1
            if index in mySet:
                mySet.remove(index)
        
print(counter)
