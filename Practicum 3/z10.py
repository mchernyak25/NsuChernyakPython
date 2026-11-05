a = float(input())
b = float(input())
c = 0
if b > a and a != 0 and b != 0:
    c += 1
while a != 0 and b != 0:
    b = a
    a = int(input())
    if b > a:
        c += 1
print(c)