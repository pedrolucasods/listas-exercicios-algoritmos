grade_1 = float(input('Informe a primeira nota: '))
grade_2 = float(input('Informe a segunda nota: '))
grade_3 = float(input('Informe a terceira nota: '))

media = (grade_1+grade_2+grade_3)/3
conceito = ''

if(media>=8 and media<=10):
    conceito = 'A'
elif(media>=7 and media<8):
    conceito = 'B'
elif(media>=6 and media<7):
    conceito = 'C'
elif(media>=5 and media<6):
    conceito = 'D'
elif(media>=0 and media<5):
    conceito = 'E'

print(f"Conceito: {conceito}")