def tempo(tempo):
    minuto = tempo/60
    hora = minuto/60
    print(f'Hora: {hora:.2f}h\nMinuto: {minuto}m\nSegundos: {tempo}s')

tempo(3000)