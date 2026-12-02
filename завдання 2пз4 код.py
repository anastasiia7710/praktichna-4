from math import *
a = 2.2
b = 8.3
k = int(input("Введіть натуральне число k (кількість кроків): "))
if k > 0:
    print("Good")
else:
    print("Помилка: k має бути натуральним числом (k > 0).") 
h = (b - a) / k
for i in range(k + 1):
    x = a + i * h
y = x**(log2(x**2 + 1))
print(f"{x:10.4f} ; {y:15.6f}")
