valore = float(input("Punteggio: "))

if (valore < 0.0 or valore > 1.0):
    print("Errore: Punteggio fuori range (deve essere compreso tra 0.0 e 1.0)")
elif (valore >= 0.9):
    print("Giudizio: A")
elif (valore >= 0.8):
    print("Giudizio: B")
elif (valore >= 0.7):
    print("Giudizio: C")
elif (valore >= 0.6):
    print("Giudizio: D")
else:
    print("Giudizio: F")