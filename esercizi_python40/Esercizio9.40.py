totale = 0
conteggio = 0

while True:
  numero = int(input("Inserisci un numero: "))
  if(numero == 0):
    break

  totale += numero
  conteggio += 1
if(conteggio > 0):
  media = totale/conteggio
print(f"\nTotale: {totale}")
print(f"Conteggio: {conteggio}")
print(f"Media: {media:.2f}")