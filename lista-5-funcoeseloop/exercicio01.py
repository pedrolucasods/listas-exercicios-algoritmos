import os,time
def convertion_system():
    while True:
        print('### Menu ###')
        print('1- Converter celsius para Fahrenheit\n2- Converter Metros para Centímetros\n3- Sair')
        option = int(input('informe uma opção: '))
        if(option == 1):
            os.system('cls')
            temp_cel = int(input('Informe a temperatura em celsius: '))
            calc_fah = (temp_cel*1.8)+32
            print(f'Temperatura: {calc_fah:.1f}°F')
        elif(option == 2):
            os.system('cls')
            meter = float(input('Informe a medida em metros: '))
            calc_cm = meter*100
            print(f'Medida: {calc_cm:.1f}cm')
        elif(option == 3):
            os.system('cls')
            print('Saindo',end="")
            for i in range(4):
                time.sleep(1)
                print('.',end="")
            break
        else:
            os.system('cls')
            print('Opção inválida')

convertion_system()



        