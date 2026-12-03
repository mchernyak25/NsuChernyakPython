with open("input4.txt") as f:
    a = f.readlines()

with open("output4.txt","w") as f1:
    for i in a:
        if len(i.rstrip('\n')) > 20:
            f1.write(i)