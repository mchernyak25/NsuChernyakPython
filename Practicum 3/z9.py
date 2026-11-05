per, dob, m = map(int, input().split())
d = 1
while per <= m:
    d += 1
    per = per * (1 + dob/100)
print(d)