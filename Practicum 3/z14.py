a = input("Введите число:")
while a.isdigit() == False:
    a = input("Ошибка. Попробуйте еще раз. Введите число:")
print(f"Введеное число {a}")