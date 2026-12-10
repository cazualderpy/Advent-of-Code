import math

with open("input.txt") as f:
    regions = [block.splitlines() for block in f.read().strip().split("\n\n")]

richtungen = [(-1, 0), (1, 0), (0, -1), (0, 1)] 

def dfs(region: list[str], position: tuple[int,int]) -> int:
    seen = {position}
    stack = [(position, 0)]
    while stack:
        ((zeile,spalte),distanz) = stack.pop()
        if region[zeile][spalte] == "S":
            return distanz
        for dz,ds in richtungen:
            nachbar = region[zeile+dz][spalte+ds]
            nachbarposition = (zeile+dz,spalte+ds)
            if nachbarposition in seen:
                pass
            elif nachbar == "#":
                pass
            else:
                stack.append((nachbarposition, distanz + 1))
                seen.add(nachbarposition)
    raise ValueError(f"kein shelter erreichbar{position}")
    

sumperregion=[]

for region in regions:
    currentsum= 0
    for index, value in enumerate(region[1]):
        if value == "@":
            currentsum+=((dfs(region,(1,index))))
    sumperregion.append(currentsum)

print(math.prod(sumperregion))





