import random

def ordem(a,b,c):
    message = ''
    if(a<b and a<c):
        if(b<c):
            message = f"{a}, {b}, {c}"
        elif(c<b):
            message = f"{a}, {c}, {b}"
        else:
            message = f"{a}, {c}, {b}"
    elif(b<a and b<c):
        if(a<c):
            message = f"{b}, {a}, {c}"
        elif(c<a):
            message = f"{b}, {c}, {a}"
        else:
            message = f"{b}, {c}, {a}"
    elif(c<a and c<b):
        if(a<b):
            message = f"{c}, {a}, {b}"
        elif(b<a):
            message = f"{c}, {b}, {a}"
        else:
            message = f"{c}, {b}, {b}"
    else:
        if(a == b and a == c):
            message = f"{a}, {b}, {c}"
        elif(a == b and a<c):
            message = f"{a}, {b}, {c}"
        elif (a == b and a>c):
            message = f"{c}, {a}, {b}"
        elif (a == c and a<b):
            message = f"{a}, {c}, {b}"
        elif (a== c and a>b):
            message = f"{b}, {a}, {c}"
        elif(b == c and b<a):
            message = f"{b}, {c}, {a}"
        elif(b == c and b>a):
            message = f"{a}, {b}, {c}"
    return message



teste = []
for i in range(3):
    numero = random.randint(1,3)
    teste.append(numero)

print(f'{teste}\n{ordem(teste[0],teste[1],teste[2])}')

