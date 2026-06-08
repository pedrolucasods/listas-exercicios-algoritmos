def perfect_number(number):
    soma = 0
    for i in range(number):
        
        if(i!=0):
            if(number%i == 0):
                print(i)
    if(soma == number):
        return 1
    else:
        return 0

print(perfect_number(10))