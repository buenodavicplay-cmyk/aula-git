vetor = []

for i in range(10):
    valor = int(input(f"Digite o {i + 1}° numero: "))
    vetor.append(valor)

maior = vetor[0]
posicao = 0

for i in range(1,10):
    if vetor[i] > maior:
        maior = vetor[i]
        posicao = i

print(f"\nNúmeros: {vetor}")
print(f"Maior valor: {maior}")
print(f"Posição do maior valor: {posicao}")