import random

n = int(input("Введите размер матрицы: "))
# Создаем матрицу
matr = [[random.randint(1, 50) for j in range(n)] for i in range(n)]

print("Исходная матрица:")
for ryad in matr:
    print(ryad)

s_glav = 0
s_poboch = 0

for i in range(n):
    s_glav += matr[i][i]
    s_poboch += matr[i][n-1-i]

# Условие из варианта 19
if s_glav > s_poboch:
    znak = "+"
else:
    znak = "-"

for i in range(n):
    matr[i][i] = znak

print("\nМатрица после замены:")
for ryad in matr:
    print(ryad)