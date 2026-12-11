with open("input.txt") as f:
    ranges = f.read().strip().split(",")

counter = 0
for bereich in ranges:
    start,ende = bereich.split("-")
    for x in range(int(start),int(ende)+1):
        s = str(x)
        for val in range(1,len(s)//2+1):
            if len(s) % val == 0:
                if s == s[:val]*(len(s)//val):
                    counter += x
                    break




print(counter)


        

