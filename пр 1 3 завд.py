N = int(input("Введіть число (від 2 до 8): "))

while not (2 <= N <= 8):
    N = int(input("Введіть знову число (від 2 до 8): "))

for i in range(N, 0, -1):
    for space in range(N - i):
        print(" ", end=" ")

    for j in range(i, 0, -1):
        print(j, end=" ")

    print()
