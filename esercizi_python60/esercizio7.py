prezzi = [20, 45, 12, 80] 
print(f"Prima: {prezzi}")

for i in range(len(prezzi)):
    prezzi[i] = prezzi[i] * 0.9

print(f"Dopo: {prezzi}")

# Prova con for prezzo in prezzi:
# for prezzo in prezzi:
#     prezzo = prezzo * 0.9
# Non modifica la lista perché `prezzo` è una variabile locale che riceve
# una copia del valore dell'elemento corrente: riassegnare `prezzo` cambia
# solo il riferimento di quella variabile, non l'elemento dentro `prezzi`.