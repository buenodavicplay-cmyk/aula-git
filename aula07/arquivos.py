#with open("teste.txt","w") as arquivo:
#    arquivo.write("Oi tudo bem")

#with open("alunos.txt","w") as arquivo:
#    arquivo.write("Matheus\n")
#    arquivo.write("Renan\n")
#    arquivo.write("Davi\n")
#    arquivo.write("Lucas\n")

with open("alunos.txt", "r") as arquivo:
    print(arquivo.read())


with open("alunos.txt", "a") as arquivo:
    arquivo.write("Rafael")