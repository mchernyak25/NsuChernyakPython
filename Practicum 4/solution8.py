with open("input8.txt", "r") as f1:
    a = f1.readlines()

with open("output8.txt", "w") as f2:
    k = 0
    for days in [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]:
        c = 0
        for i in range(days):
            c += int(a[k])
            k += 1
        f2.write(str(c / days) + "\n")