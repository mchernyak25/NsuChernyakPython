with open ("input3.txt", "r") as f:
    a = f.readlines()

with open ("output3.txt", "w") as f1:
    s = ""
    for i in a:
        s += i[0]
    f1.write(s)