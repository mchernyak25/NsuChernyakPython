a = int(input())
n = 2
while n < a:
    s = 0
    for i in range(1, n):
        if n % i == 0:
            s += i
    if s == n:
        print(n)
    n += 1