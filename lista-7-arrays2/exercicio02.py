import random
# movimentacoes = [x for x in [random.randint(-15,100) for i in range(15)] if x !=0]
movimentacoes = []
while True:
    entrada = float(input('Informe a movimentação: '))
    if(entrada!=0):
        movimentacoes.append(entrada)
    else:
        break
        

data = {
    "Movimentações":movimentacoes,
    "Total arrecadado": sum([int(x) for x in movimentacoes if x>0]),
    "Total de despesas": sum([int(x) for x in movimentacoes if x<0])
}

data['Saldo'] = data.get('Total arrecadado') + data.get('Total de despesas')
data['Status'] = 'Deu lucro!' if int(data.get('Saldo'))>0 else 'Deu preju'

for key,value in data.items():
    print(f'{key}: {value}')