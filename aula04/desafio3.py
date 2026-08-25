quantidade = int(input("Digite a quantidade de termos: "))

a = 0
b = 1

for i in range(quantidade):
    if i == 0:
        print(a, end="")
    elif i == 1:
        print(" ", b, end="")
    else:
        c = a + b
        print(" ", c , end="")
        a = b
        b = c