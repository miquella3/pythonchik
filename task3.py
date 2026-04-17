import random

n = int(input("Введите размер массива: "))
# Создаем список из случайных чисел
A = [round(random.uniform(0, 10), 2) for i in range(n)]
print("Массив A:", A)

B = []
for i in range(len(A)):
    if A[i] < i: # Условие варианта 19
        B.append(A[i])

B.sort(reverse=True) # Сортировка по убыванию
print("Массив B:", B)