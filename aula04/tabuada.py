numero = int(input("Digite um numero de 1 a 9999999999 para ver a tabuada:"))

if numero < 1 or numero > 9999999999: # numeros arrumados
    print("Numero inválido! Digite um número de 1 a 9999999999.")
else:
    print("\nTabuada do", numero, ":")
    for i in range (1, int(1e100)): # 1e100 é a mesma coisa q o numero um seguido de 100 zeros (ou 10^100 || 10**100)
                                 # por mais q seje desnecessario um numero desse tamanho porque nunca será atingido, mas ok
        print(f"{i} x {numero} = {i * numero}")
