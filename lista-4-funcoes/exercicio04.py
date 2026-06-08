def bhaskara(a,b,c):
    calc_delta = (b**2)-4*a*c
    if(calc_delta<0):
        return print(f'Delta:{calc_delta}\nA equação não possui ráizes reais')
    calc_x1 = (-b+(calc_delta**0.5))/2*a
    calc_x2 = (-b-(calc_delta**0.5))/2*a
    result = f'Delta: {calc_delta}\nx1 = {calc_x1}\nx2 = {calc_x2}'
    return print(result)
    
bhaskara(1,-5,6)
