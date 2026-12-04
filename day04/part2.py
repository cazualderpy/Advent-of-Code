with open("input.txt") as f:
    barcode = "".join(f.read().split())


my_dict = dict()
counter = 0
for k in range(1, len(barcode) + 1):
    my_dict.clear()
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        if i % k in my_dict and my_dict[i % k] != c:
            break
        my_dict[i % k] = c
    else:
        counter += k
        break

print(counter)

