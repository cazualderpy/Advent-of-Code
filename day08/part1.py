with open("input.txt") as f:
    werte = dict(zeile.split(": ") for zeile in f.read().splitlines() if zeile)

password = werte["Seed"]
pwstart = int(werte["Password start"])
pwlength = int(werte["Password length"])
counter = 1
position = 0

while len(password) < pwstart + pwlength:
    addon = password[position : position + counter][::-1]
    password += addon
    position +=1
    counter +=1


print(password[pwstart - 1 : pwstart - 1 + pwlength])

