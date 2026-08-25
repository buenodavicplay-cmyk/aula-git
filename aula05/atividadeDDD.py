ddd_cidades = {
    59: "New York",
    24: "New Jersey",
    48: "Las Vegas",
    37: "Miami",
    19: "Los Angeles",
    98: "Chigaco",
    76: "Orlando",
    67: "Boston",
    84: "San Francisco",
}

ddd_usuario = int(input("Digite o DDD que deseja saber a cidade: "))

if ddd_usuario in ddd_cidades:
    print(ddd_cidades[ddd_usuario])
else:
    print("DDD não cadastrado")