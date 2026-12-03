try:
    with open("input6.txt","r") as f:
        a = f.readlines()
        n = int(a[0])
        if n == len(a) - 1:
            res = "YES"
        else:
            res = "NO"

    with open("output6.txt","w") as f2:
        f2.write(res)

except ValueError:
    with open("output6.txt","w") as f3:
        f3.write("ERROR")