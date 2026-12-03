with open("input7.txt","r") as f1:
    a = f1.readlines()

with open("input7.txt","w") as f2:
    for i in a:
        if i.rstrip() != "100":
            f2.write(i)
