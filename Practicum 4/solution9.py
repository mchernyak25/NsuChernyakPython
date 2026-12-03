import os

with open("input9.txt", "r") as f:
    a = f.readlines()

os.makedirs("simple", exist_ok=True)

with open("simple/output9.txt", "w") as f:
    for i in range(len(a)):
        if (i + 1) % 2 == 0:
            f.write(a[i])