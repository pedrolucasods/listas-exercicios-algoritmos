grade_1 = float(input('Informe a primeira nota: '))
grade_2 = float(input('Informe a segunda nota: '))
grade_3 = float(input('Informe a terceira nota: '))

media = (grade_1+grade_2+grade_3)/3
conceito = ''

if(media>=0 and media<3):
    conceito = 'Reprovado'
elif(media>=3 and media<7):
    conceito = 'Exame'
elif(media>=7 and media<=10):
    conceito = 'Aprovado'

print(f"Media: {media}\nConceito: {conceito}")