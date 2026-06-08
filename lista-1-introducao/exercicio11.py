# Elabore um algoritmo para fazer a conversão de graus fahrenheit (º F) para
# graus celsius (º C). A fórmula para conversão é: c= 5/9 * (f-32)

grau_fah = int(input('Informe o grau em Fahrenheit: '))
calc_cel = (5/9)*(grau_fah-32)

print(f"A temperatura em cel é {calc_cel:.1f}°")