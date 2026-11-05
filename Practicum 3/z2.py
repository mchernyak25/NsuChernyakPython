a = str(input())
c = 0
s = ""
for j in a:
    if (c % 2) != 0:
        s += j
    c += 1
print(s)