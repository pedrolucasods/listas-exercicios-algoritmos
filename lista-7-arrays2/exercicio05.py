import random,os
votos = [random.randint(1,3) for i in range(20)]

data = {
    "Votos":votos,
    "Ruim": (len([x for x in list(map(lambda x: x if x == 1 else 0,votos)) if x !=0])/2)*10,
    "Bom": (len([x for x in list(map(lambda x: x if x == 2 else 0,votos)) if x!=0])/2)*10,
    "Excelente": (len([x for x in list(map(lambda x: x if x == 3 else 0,votos)) if x!=0])/2)*10,
}

maior_nota = 0
key_vencedor = ''

for key,value in data.items():
    if key == "Votos":
        pass
    else:
        if value>maior_nota:
            key_vencedor=key
            maior_nota=value
        data[key] = f'{value:.2f}%'

data['Vencedor'] = key_vencedor

os.system('cls')
for key,value in data.items():
    print(f"{key}: {value}")