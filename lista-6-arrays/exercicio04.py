import random 


numbers = [int(input('Informe um número: ')) for i in range(8)]
maior = 0

for n in range(8):
    if(numbers[n]>maior):
        maior = numbers[n]
    else:
        pass


data={
    "Lista":numbers,
    "Maior": maior
}

for key,value in data.items():
    print(f"{key}: {value}")