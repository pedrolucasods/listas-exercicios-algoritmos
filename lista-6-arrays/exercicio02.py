import random
numbers = [13,7]

contador = 0
while True:
    n = random.randint(1,50)
    if (contador !=6):
        if(n%2 == 0):
            numbers.append(n)
            contador +=1
        if(n%3 == 0 and (n not in numbers) ):
            numbers.append(n)
            contador +=1
    else:
        break

data = {
    "Numbers": numbers,
    "Multiplos de dois": [ x for x in numbers if x%2 == 0],
    "Multiplos de três": [x for x in numbers if x%3 == 0]
}

for key,value in data.items():
    print(f"{key}: {value}")
