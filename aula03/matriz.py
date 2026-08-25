numero = int(input("Digite um numero de -9999999999 a 9999999999 para ver a tabuada:"))

if numero < -9999999999 or numero > 9999999999:
    print("Numero inválido! Digite um número de -9999999999 a 9999999999.")
else:
    print("\nTabuada do", numero, ":")
    for i in range(-9999999999, 10000000000):
        print(f"{i} x {numero} = {i * numero}")