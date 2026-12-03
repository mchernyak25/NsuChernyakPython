with open ("input2.txt", "r") as f:
    a = f.readlines()

with open ("output2.txt", "w") as f1:
    for i in a:
        if i[0] == "A" or i[0] == "a":
            f1.write(i)
