with open ("input10.txt", "r") as f:
    res = []
    a = f.readlines()
    q = a[0].split(".")
    cd = int(q[0])
    cm = int(q[1])
    kolvo = int(a[1])
    for i in range(2, kolvo + 2):
        numb = (a[i].split(" "))[0]
        day = int(((a[i].split(" "))[1]).split(".")[0])
        mon = int(((a[i].split(" "))[1]).split(".")[1])
        r = (cm - mon) * 31 + cd - day
        if r > 3:
            res.append(numb + "\n")
with open("output10.txt", "w") as f1:
    for i in res:
        f1.write(i)