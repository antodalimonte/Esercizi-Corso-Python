numeri = [12, 7, 3, 20, 15, 8, 1]

pari = []
dispari = []

for numero in numeri:
    if numero % 2 == 0:
        pari.append(numero)
    else:
        dispari.append(numero)

print(f"Numeri pari: {pari} (lunghezza: {len(pari)})")
print(f"Numeri dispari: {dispari} (lunghezza: {len(dispari)})")