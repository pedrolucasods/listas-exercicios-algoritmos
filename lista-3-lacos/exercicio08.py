qtd_impar = 0
soma_impar = 0

qtd_par = 0
soma_par = 0


quantidade_n = int(input('Informe uma quantidade de número: '))

for i in range(quantidade_n+1):
    if i == 0:
        pass
    else:
        if(i%2 == 0):
            qtd_par+=1
            soma_par +=i
            
        else:
            qtd_impar+=1
            soma_impar+=i
            

print(f'\nQuantidade de impares: {qtd_impar}\nSoma impars: {soma_impar}\n\nQuantidade de pares: {qtd_par}\nSoma de pares: {soma_par}\n')