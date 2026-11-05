a = int(input())
c = 0
while c < int(a**0.5 + 1):
    if c ** 2 == a:
        print("Является полным квадратом")
        break
    c += 1
else:
    c = 0
    fl = 0
    while fl == 0:
        a = int(input("Введите другое число: "))
        while c < int(a ** 0.5 + 1):
            if int(a ** 0.5) * int(a ** 0.5) == a:
                print("Число является полным квадратом")
                fl = 1
            c += 1
