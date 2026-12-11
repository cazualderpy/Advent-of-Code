with open("input.txt") as f:
    ranges = f.read().strip().split(",")

counter = 0
for bereich in ranges:
    start,ende = bereich.split("-")
    for x in range(int(start),int(ende)+1):
        s = str(x)
        if len(s) % 2 == 0:
            h = len(s)//2
            if s[:h] == s[h:]:
                counter += x


print(counter)


        

