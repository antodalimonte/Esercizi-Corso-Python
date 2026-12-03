def massimo_di_due(a, b):
    if a > b:
        return a
    else:
        return b
    
def massimo_di_tre(a, b, c):
    return massimo_di_due(massimo_di_due(a, b), c)

print(massimo_di_tre(3, 9, 4))
print(massimo_di_tre(-1, -5, -2))
print(massimo_di_tre(7, 7, 2))