n = int(input())
a = 2
while a < n:
    fl = 0
    for q in range(1, a):
        if a % q == 0 and q != 1:
            fl = 1
    if fl == 0:
        print(a)
    a += 1

