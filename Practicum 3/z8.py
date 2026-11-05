a = int(input())
q = 1
while 2 ** q < a:
    q += 1
print(q)