try:
    with open ("history.txt", "a") as f:
        print("Напишите два числа и операцию через пробел")
        a = (str(input())).split()
        if a[1] == "+":
            q = int(a[0]) + int(a[2])
        elif a[1] == "*":
            q = int(a[0]) * int(a[2])
        elif a[1] == "-":
            q = int(a[0]) - int(a[2])
        elif a[1] == "/":
            q = int(a[0]) / int(a[2])
        f.write(str(q) + "\n")
except ZeroDivisionError:
    print('Деление на ноль')
except ValueError:
    print('Некоректный ввод')
