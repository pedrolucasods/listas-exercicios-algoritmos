ladoA = int(input('Informe o valor do lado A: '))
ladoB = int(input('Informe o valor do lado B: '))
ladoC = int(input('Informe o valor do lado C: '))
is_triang = True


if not ((ladoA < ladoB+ladoC) and (ladoB < ladoA+ladoC) and (ladoC < ladoA+ladoB)):
    is_triang = False

if is_triang:
    if (ladoA == ladoB) and (ladoB == ladoC):
        print('O triangulo é Equilátero')
    elif (ladoA == ladoB) or (ladoA == ladoC) or (ladoB == ladoC):
        print('O triangulo é Isóceles')
    elif (ladoA != ladoB) and (ladoA != ladoC) and (ladoB != ladoC):
        print('O triângulo é Escaleno')
else:
    print('Não é um triângulo')