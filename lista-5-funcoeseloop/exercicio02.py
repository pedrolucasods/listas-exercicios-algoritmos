import os,time

def bank():
    saldo = 0
    while True:
        print("### Banco Mais Grana ###")
        print("1- Ver Saldo\n2- Depositar\n3- Sacar\n4- Sair")
        opcao = int(input('Informe um opção: '))

        if(opcao == 1):
            os.system('cls')
            print(f"Saldo: R${saldo:.2f}")

        elif(opcao == 2):
            os.system('cls')
            valor_deposito = float(input('Informe o valor para depósito '))
            if not(depositar(saldo,valor_deposito)):
                os.system('cls')
                print('Falha ao depositar!')
            else:
                os.system('cls')
                saldo = depositar(saldo,valor_deposito)
                print(f"Valor de R${valor_deposito:.2f} foi adicionado\nSaldo atual: R${saldo:.2f}")

        elif(opcao == 3):
            os.system('cls')
            valor_saque = float(input('Informe o valor de saque: '))
            if not(saque(saldo,valor_saque)):
                os.system('cls')
                print('Falha ao sacar!')
            else:
                os.system('cls')
                saldo = saque(saldo,valor_saque)
                print(f"Valor de R${valor_saque:.2f} foi sacado!\nSaldo atual: R${saldo:.2f}")

        elif(opcao == 4):
            os.system('cls')
            print(end="")
            for i in 'saindo...!':
                time.sleep(0.3)
                print(i,end="")
            break
        
        else:
            os.system('cls')
            print("Opção inválida!")


def saque(saldo,valor):
    if(valor>saldo or valor<0.1):
        return False
    else:
        return saldo-valor
    
def depositar(saldo,valor):
    if(valor<0.1):
        return False
    else:
        return saldo+valor
    
bank()