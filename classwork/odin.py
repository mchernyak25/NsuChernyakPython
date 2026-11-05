n = int(input())
for a in range(100, n+1):
    c = 0
    for i in str(a):
        q = 1
        for j in range(1, int(i)+1):
            q *= j
        c += q
    if c == n:
        print(n)