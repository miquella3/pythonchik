# Вариант 19
x = float(input("Введите x: "))
y = float(input("Введите y: "))
z = float(input("Введите z: "))

s = x + y + z
p = x * y * z

if s > p:
    res = s
else:
    res = p

print("Результат Y =", res)