import random

elements = []
for i in range(6):
    elements.append(random.randint(1,20))

data = {
    "Numeros":elements,
    "Quantidade pares":len([ x for x in (list(map(lambda x: x if x%2 == 0 else 0, elements))) if x!=0]),
    "Numeros pares": [x for x in (list(map(lambda x: x if x%2 == 0 else 0, elements))) if x!=0],
    "Quantidade impares":len([x for x in (list(map(lambda x: x if x%2 !=0 else 0, elements))) if x!=0]),
    "Numeros impares": [x for x in (list(map(lambda x: x if x%2 !=0 else 0, elements))) if x!=0]
}

for key,value in data.items():
    print(f"{key}: {value}")

