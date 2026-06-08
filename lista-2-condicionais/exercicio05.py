cont = 0
for i in range(5):
    number = int(input('INforme um valor: '))
    if(number>100):
        cont+=1
    
print(f"Quantidade de números maiores que 100: {cont}")