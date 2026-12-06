from collections import deque

with open("input.txt") as f:
    knoepfe = f.read().split()


def press(wert: int, knopf: str) -> int:
    knopf = knopf.strip("[]")
    if "*" in knopf:
        return wert * int(knopf[1:])
    elif "/" in knopf:
        return wert // int(knopf[1:])
    elif knopf == "oct":
        if wert == 0:
            return 0
        solution = ""
        while wert > 0:
            solution = str(wert % 8) + solution
            wert = wert // 8
        return int(solution)
    elif knopf == "bksp":
        return 0 if wert < 10 else wert // 10
    elif "->" in knopf:
        a, b = knopf.split("->")
        solution = ""
        for char in str(wert):
            solution += b if char == a else char
        return int(solution)
    else:
        return int(f"{wert}{knopf}")


def press_mit_limit(wert: int, knopf: str) -> int:
    neu = press(wert, knopf)
    return wert if neu > 9999 else neu


gesehen = {0}               
warteschlange = deque([0])  

while warteschlange:
    wert = warteschlange.popleft()
    for knopf in knoepfe:
        neu = press_mit_limit(wert, knopf)
        if neu not in gesehen:      
            gesehen.add(neu)
            warteschlange.append(neu)

print(sum(gesehen))
