from collections import Counter
import math

with open("input.txt") as f:
    ids = [int(line) for line in f.read().split()]

haeufigste = Counter(ids).most_common(3)
print(math.prod(wert for wert, anzahl in haeufigste))    

seltenste = Counter(ids).most_common()[:-4:-1]
print(math.prod(wert for wert, anzahl in seltenste))    
