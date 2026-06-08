import random

def verificar_numeros():
    contador_negativo = 0
    soma_negativo = 0
    contador_positivo = 0
    soma_positivo = 0
    for i in range(100):
        numero = random.randint(-100,100)
        if(numero<0):
            contador_negativo+=1
            soma_negativo+=numero
        else:
            contador_positivo+=1
            soma_positivo+=numero
    dados ={
        "soma positvios":soma_positivo,
        "media positivos":f"{soma_positivo/contador_positivo:.2f}",
        "Soma negativos":soma_negativo,
        "Quantidade negativos":contador_negativo,
        "Media Negativo":f"{soma_negativo/contador_negativo:.2f}",
        "Diferença":soma_positivo+soma_negativo
    }

    for key,value in dados.items():
        print(f"{key}: {value}")

verificar_numeros()