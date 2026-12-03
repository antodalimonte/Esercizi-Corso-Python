dispensa = ["pasta", "riso", "olio", "sale"]

scelta_utente = input("Cosa vuoi cercare nella dispensa?: ")

def prodotto_in_dispensa(prodotto):
    # return prodotto in dispensa
    for  i in range(len(dispensa)):
        if prodotto == dispensa[i]:
            return True

if prodotto_in_dispensa(scelta_utente):
    print(f"Il prodotto {scelta_utente} c'è già nella dispensa")
else:
    dispensa.append(scelta_utente)

print(f"Dispensa aggiornata: {dispensa}")