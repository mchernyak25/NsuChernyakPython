a = int(input())
c = 0
for i in range(1, int(a**0.5 + 1)):
    for j in range(1, int(a ** 0.5 + 1)):
        if i ** 2 + j ** 2 == a:
            c += 1
print(c//2)