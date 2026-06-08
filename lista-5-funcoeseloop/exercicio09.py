import os,random

def media_salario():
    contador_geral = 0
    soma_geral = 0
    soma_sem_filho = 0
    contador_sem = 0
    soma_um_filho = 0
    contador_um = 0
    soma_dois_filho = 0
    contador_dois = 0
    running = True
    while running:
        opcao = int(input('1 - Informar\n2 - sair\nInforme um opcao: '))
        if(opcao == 1):
            contador_geral+=1
            os.system('cls')
            nome = input('Informe seu nome: ')
            qtd_filhos = int(input('Informe a quantidade de filhos: '))
            # qtd_filhos = random.randint(0,3)
            # print(qtd_filhos)
            salario = float(input('Infomre o seu sálario: '))
            # salario = random.randint(1000,3000)
            # print(salario)
            soma_geral+=salario
            if(qtd_filhos <0 ):
                print('Quantidade In´valida!')
                break
            if(qtd_filhos == 0):
                soma_sem_filho += salario
                contador_sem+=1
            elif(qtd_filhos == 1):
                soma_um_filho+=salario
                contador_um+=1
            elif(qtd_filhos == 2):
                soma_dois_filho +=salario
                contador_dois += 1
            else:
                pass
        else:
            running = False
    if(running == False):
        media_sem = soma_sem_filho/contador_sem if contador_sem>0 else 0
        media_um = soma_um_filho/contador_um if contador_um>0 else 0
        media_dois = soma_dois_filho/contador_dois if contador_dois>0 else 0
        dados = {
            "media geral R$":soma_geral/contador_geral,
            "media sem filho" : media_sem,
            "Media um filho" : media_um,
            "Media dois filhos" : media_dois,
            "Maior media ": media_um if media_um>media_dois else media_dois
        }

        os.system('cls')
        for keys, values in dados.items():
            print(f"{keys}: {values}")


media_salario()