from math import *
e = 0.001
S = 0.0
n = 1
a = log(n + 1) / n
if abs(a) < e:
    print("Good")
S += a
print(f"{n:4} | {a:15.6f} | {S:15.6f}")
n += 1
print(f"Сума: {S:.6f}")
print(f"Додано членів: {n - 1}")
print(f"Останній n (який не задовольнив умову): {n}")
print(f"Значення цього n: {a:.6f} (< {e})")
