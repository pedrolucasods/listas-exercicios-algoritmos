troco = 0
qtd_bilhete = 0
menu = 'Tipo de bilhetes\n1- Unitário R$1,30\n2- Duplo R$2,60\n3- 10 viagens R$12,00'
mostrar_message = True
print(menu)

tipo_bilhete = int(input('\nInforme um tipo de bilhete: '))
valor_pago = float(input('Informe o valor pago: '))

if(tipo_bilhete == 1):
    qtd_bilhete = int(valor_pago/1.30)
    if(valor_pago%1.30 != 0):
        troco = valor_pago-(qtd_bilhete*1.30)

elif(tipo_bilhete == 2):
    qtd_bilhete = int(valor_pago/2.60)
    if(valor_pago%2.60 != 0):
        troco = valor_pago-(qtd_bilhete*2.60)

elif(tipo_bilhete == 3):
    qtd_bilhete = int(valor_pago/12.00)
    if(valor_pago%12.00 != 0):
        troco = valor_pago-(qtd_bilhete*12.00)
else:
    mostrar_message = False


message_qtd_bilhete = f'Quantidade de bilhetes {qtd_bilhete}' if qtd_bilhete>0 else 'Não foi possível comprar nenhum bilhete'
message_troco = f'Troco: R${troco:.2f}' if troco>0 else f'Não possui troco!'

message_completa = f'Valor pago:{valor_pago}\n{message_qtd_bilhete}\n{message_troco}' if mostrar_message else 'Opção inválida!'

print(message_completa)