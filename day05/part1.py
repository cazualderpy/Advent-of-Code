
with open("input.txt") as f:
    knoepfe = f.read().split()  # ["[*8]", "[8]", "[oct]", ...]

mySet = set()
def press(wert:int,knopf:str) -> int:
    knopf = knopf.strip("[]")
    if "*" in knopf:
        zahl = int(knopf[1:])
        return wert * zahl
    elif "/" in knopf:
        zahl = int(knopf[1:])
        return wert // zahl
    elif knopf == "oct":
        if wert == 0:
            return 0
        solution = ""
        while wert > 0:
            rest = wert % 8
            solution = str(rest) + solution  
            wert = wert // 8  
        return int(solution)
    elif knopf =="bksp":
        if wert < 10:
            return 0
        else:
            return wert //10
    elif "->" in knopf:
        solution = ""
        a, b = knopf.split("->")
        for char in str(wert):
            if char == a:
                solution += b 
            else:
                solution +=char
        return int(solution)
            
    else:
        return int(f"{wert}{knopf}")

start = 0
for k1 in knoepfe:
    w1 =press(start,k1)
    mySet.add(w1)
    for k2 in knoepfe:
        w2 = press(w1,k2)
        mySet.add(w2)
        for k3 in knoepfe:
            mySet.add(press(w2,k3))

print(sum(mySet))



     
