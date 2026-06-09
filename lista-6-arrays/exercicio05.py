import random 
list_a = [random.randint(1,10) for i in range(6)]
list_b = [random.randint(1,10) for i in range(6)]

data={
    "Lista a": list_a,
    "Lista b": list_b,
    "Lista soma":[list_a[i]+list_b[i] for i in range(6)]
}

for key,value in data.items():
    print(f"{key}: {value}")