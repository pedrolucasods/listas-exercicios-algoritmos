import random,os

# qtd_produtos = random.randint(1,20)
# produtos = [random.randint(1,100) for i in range(qtd_produtos)]

produtos = []
while True:
    valores = float(input('Informe os preços: '))
    if(valores<1):
        break
    produtos.append(valores)

data = {
    "Produtos":produtos,
    "Quantidade de produtos":len(produtos),
    "Valor bruto": f"R${sum(produtos):.2f}",
}


data['Valor do desconto'] = f'R${sum(produtos)*0.05:.2f}' if len(produtos)>10 else f'R${0:.2f}'
data['Total da Comprar'] = f'R${sum(produtos)-(sum(produtos)*0.05):.2f}' if len(produtos)>10 else data.get('Valor bruto')


os.system('cls')
for key,value in data.items():
    print(f"{key}: {value}")