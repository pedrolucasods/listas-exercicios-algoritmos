funcionarios = ['Ana', 'Bruno', 'Carlos', 'Diana']
salarios = [1500.0, 3200.0, 1800.0, 4500.0]

new_salario = list(map(lambda x: x+(x*0.15) if x<=2000 else x+(x*0.1),salarios))


holorite = {}
for i in range(len(funcionarios)):
    holorite[funcionarios[i]] = new_salario[i]

for key,value in holorite.items():
    print(f"{key}: {value}")
