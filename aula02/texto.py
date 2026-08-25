convidados = ["dedo","letra","quantidade","etnocentrismo","niilismo","veias","tripas","dentes","dor","sofrimento","morte","tortura","para","SEMPRE"]

print("os convidados são: "+ str(convidados))

convidados.append("metamorfo")
print(convidados)

convidados.insert(0, "guatemala")
print(convidados)

del convidados[3]
print(convidados)

convidadoRemovido = convidados.pop()
print(convidadoRemovido)

convidados.remove("Ana")
print(convidados)