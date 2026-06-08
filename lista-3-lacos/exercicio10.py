
for j in range(20000):
    primo = True
    if((j <1 or j == 1)or (j%2 == 0 and j !=2)):
        primo = False
    else:
        for i in range(3,int(j**0.5)+1, 2):
            if(j%i == 0):
                primo = False
                break
        if(primo):
            print(j)

print(primo)