from collections import Counter
import math

with open("input.txt") as f:
    ids = [int(line) for line in f.read().split()]

least_frequent = Counter(ids).most_common()[:-4:-1]
print(math.prod(value for value, count in least_frequent))    
