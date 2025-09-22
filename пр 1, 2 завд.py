import math

print("Число | Корінь(числа)")
print("---------------------")

for i in range(100, 0, -1):
    root = math.sqrt(i)
    print(f"{i} | {root:<.3f}")
