from collections import Counter
import math

with open("input.txt") as f:
    ids = [int(line) for line in f.read().split()]

most_frequent = Counter(ids).most_common(3)
print(math.prod(value for value, count in most_frequent))    
