a = float(input("введіть 1 дійсне число від 1 до 100 - "))
while not (1<=a<=100):
    a = float(input("введіть 1 дійсне число від 1 до 100 - "))

b = float(input("введіть 2 число від 1 до 100 - "))
while not (1<=b<=100):
     b = float(input("введіть 2 дійсне число від 1 до 100 - "))

if a < b:
    x = b / a + 1
elif a == b:
    x = 25
else:
    x = (a ** 3 - 5) / b

print('x=', x)