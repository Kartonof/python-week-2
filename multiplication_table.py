num = int(input("Введите число: "))

print(f"Таблица умножения на число {num}")

for i in range(1, 11):
    sum = num * i
    print(f"{num} X {i} = {sum}")
