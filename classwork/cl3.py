try:
    with open ("notes.txt", "r") as f:
        count = 0
        for i in f:
            count += 1
            print(count, i.rstrip())

except FileNotFoundError:
    print("Файла нет")