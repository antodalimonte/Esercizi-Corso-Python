def e_pari(n):
    return n % 2 == 0

for numero in range(1, 6):
    if e_pari(numero):
        print(f"{numero} è pari")
    else:
        print(f"{numero} è dispari")