def ola(nomeUsuario):
    print("Oi, ", nomeUsuario)
#ola()

#def velocidade(tempo, distancia = 1000):
#   print(distancia/tempo)
#velocidade(25)

def menor(a, b):
    if a <= b:
        return a
    else:
        return b
    

a = 10
b = 1
#print("O menor valor entre", a ,"e",b,"é",menor(a,b))

def prepara_acai(*ingredientes, tamanho="medio"):
    print("\n Preparando um Açaí", tamanho,"com os seguintes ingredientes: ")
    for ingrediente in ingredientes:
        print("-", ingrediente)

#prepara_acai("Morango","Banana")
#prepara_acai("Banana","Kiwi","Leite em pó", tamanho="Grande")
#prepara_acai("Morango", tamanho="Pequeno")
#prepara_acai()

def menor(lista):
    menorValor = lista[0]
    for i in lista:
        if (i < menorValor):
            menorValor = i
        return menorValor
    
def maior(lista):
    maiorValor = lista[0]
    for i in lista:
        if (i < maiorValor):
            maiorValor = i
        return maiorValor

def maiorEmenor(lista):
    print("Maior:",maior(lista))
    print("Menor:",menor(lista))

maiorEmenor([4,5,6,2,1,3])


def dobraLencol(lencol,gaveta):
    if(lencol < gaveta):
        return 0
    else:
        return 1 + dobraLencol(lencol/2, gaveta)
    
print("A quantidade de dobras foi:",dobraLencol(200,25))