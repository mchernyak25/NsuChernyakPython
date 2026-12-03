with open ("notes.txt", "w") as f:
    print("Введите строки")
    l = (str(input()))
    while l != "":
        f.write(l + "\n")
        l = (str(input()))

