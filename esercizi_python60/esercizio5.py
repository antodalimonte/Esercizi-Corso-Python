voti = [6, 8, 5, 9, 7, 4, 8]

somma = 0
massimo = voti[0]
minimo = voti[0]

for voto in voti:
    somma += voto
    if voto > massimo:
        massimo = voto
    elif voto < minimo:
        minimo = voto

media = round(somma / len(voti), 2)

print(f"Somma: {somma}")
print(f"Media: {media}")
print(f"Voto massimo: {massimo}")
print(f"Voto minimo: {minimo}")