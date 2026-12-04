with open("input.txt") as f:
    barcode = [(line) for line in f.read().split()]


my_dict = dict()
counter = 0
for code in barcode:
    for k in range(1,len(code)+1):
        my_dict.clear()
        for i,c in enumerate(code):
            if c == "?":
                continue
            if i % k in my_dict and my_dict[i % k] != c:
                break
            my_dict[i % k] = c
        else:
            counter += k
            break
print(counter)



