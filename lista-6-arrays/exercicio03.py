import random

logic_class = []
language_class = []

while True:
    number_language = random.randint(1,20)
    number_logic = random.randint(1,20)
    if(len(language_class)!=8):
        if(number_language in language_class):
            pass
        else:
            language_class.append(number_language)
    if(len(logic_class)!=10):
        if(number_logic in logic_class):
            pass
        else:
            logic_class.append(number_logic)
    else:
        break

same_class = [x for x in logic_class if x in language_class]

data = {
    "Aluno logica de programção":sorted(logic_class),
    "Alunos linguagem de programação":sorted(language_class),
    "Alunos na mesmas aulas":sorted(same_class)
}

for key,value in data.items():
    print(f"{key}: {value}")