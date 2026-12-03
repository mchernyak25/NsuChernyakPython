try:
    with open("input5.txt","r") as f:
        a = f.readlines()
        i = int(a[0]) / int(a[1]) + int(a[2])
    with open("output5.txt","w") as f1:
        f1.write(str(i))
except ValueError:
    with open("output5.txt","w") as f3:
        f3.write("data error")
except ZeroDivisionError:
    with open("output5.txt","w") as f2:
        f2.write("division by 0")
