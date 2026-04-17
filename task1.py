import math

# Вариант 19
x = float(input("Введите x: "))
a = float(input("Введите a: "))
b = float(input("Введите b: "))

# Считаем числитель и знаменатель отдельно
verh = math.atan(math.exp(math.sqrt(math.log(x)))) + math.exp(a + b)
niz = 1 + (x**2) * (math.sin(x)**2) + math.cos(x**2)
modul = abs(a - math.tan(x))

z = (verh / niz) - modul

print("Результат z =", z)