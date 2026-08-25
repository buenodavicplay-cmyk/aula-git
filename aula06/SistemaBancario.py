def menu():
    print("\n===== BANCO =====")
    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

def consultar_saldo(saldo):
    print(f"\nSaldo atual: R$ {saldo:.2f}")

def depositar(saldo):
    valorDeposito = float(input("Digite o valor de depósito: R$ "))

    if valorDeposito > 0:
        saldo += valorDeposito
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido!")

    return saldo

def sacar(saldo):
    valorSaque  = float(input("Digite o valor do saque: R$ "))

    if valorSaque <= 0 :
        print("Valor inválido")
    elif valorSaque > saldo:
        print("Saldo insuficiente")
    else:
        saldo -= valorSaque
        print("Saque realizado com sucesso")

    return saldo

saldo = 1000

while True:
    menu()
    opcao = input("Escolha uma opção ")

    if opcao == "1":
        consultar_saldo(saldo)

    elif opcao == "2":
        saldo = depositar(saldo)
    
    elif opcao == "3":
        saldo = sacar(saldo)

    elif opcao == "4":
        print("Obrigado por utilizar nosso banco")
        break

    else:
        print("Opção inválida")