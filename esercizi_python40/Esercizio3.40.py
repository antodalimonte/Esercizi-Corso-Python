numero = int(input("Inserisci un numero: "))

somma = 0
contatore = 1

while contatore <= numero:
    somma += contatore
    contatore += 1

print(f"Somma: {somma}")