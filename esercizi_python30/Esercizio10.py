lato1 = float(input("Inserisci il 1° lato: "))
lato2 = float(input("Inserisci il 2° lato: "))
lato3 = float(input("Inserisci il 3° lato: "))

if (lato1 < lato2 + lato3) and (lato2 < lato1 + lato3) and (lato3 < lato1 + lato2):
    if(lato1 == lato2 == lato3):
       print("Il triangolo è Equilatero")
    elif (lato1 == lato2 or lato2 == lato3 or lato1 == lato3):
       print("Il triangolo è Isoscele")
    else:
       print("Il triangolo è Scaleno")
else:
    print("Errore: I lati inseriti non formano un triangolo")