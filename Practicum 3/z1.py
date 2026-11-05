a = 100
c = 0
while a != 1000:
    if a % 17 == 0:
        c += 1
        print(a, end=" ")
    a += 1
print("\n" + str(c))
