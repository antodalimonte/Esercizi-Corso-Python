righe = 5
colonne = 5
griglia = []
prodotto = 0

for r in range(righe):
    riga = []
    for c in range(colonne):
        riga.append((r + 1) * (c + 1))
    griglia.append(riga)
for riga in griglia:
    print(riga)

r = griglia[0][2]
c = griglia[1][1]
prodotto = r  * c
print(f"3 x 4 = {prodotto}")