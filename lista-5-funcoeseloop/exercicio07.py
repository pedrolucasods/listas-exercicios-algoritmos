def info_numeros():
    contador = 0
    media = 0
    soma = 0
    maior = 0
    menor = 0
    while True:
        numero = int(input('Digite um valor negativo para encerrar\nInforme um valor: '))
        if(numero < 0):
            media = soma/contador
            break
        soma+=numero
        contador+=1
        if(contador == 1):
            maior = numero
            menor = numero
        if(numero>maior):
            maior = numero
        if(numero<menor):
            menor = numero
            
    dados = {"contador":contador,"media":f"{media:.2f}","menor":menor,"maior":maior}
    for key, value in dados.items():
        print(f"{key}: {value}")

info_numeros()