import os

nomes = [input('Informe o nome do aluno: ') for i in range(6)]
os.system('cls')
medias = [input(f'Informe a media do {nomes[i]}: ') for i in range(6)]
acima = 0

data = {
    "media geral":f'{sum(int(i) for i in medias)/len(medias):.2f}'
}

for i in range(len(medias)):
    data[f"Media do {nomes[i]}"] = medias[i]
    if(medias[i]>data.get("media geral")):
        acima+=1
data['Quantidade acima da media'] = acima

os.system('cls')
for key,value in data.items():
    print(f"{key}: {value}")

