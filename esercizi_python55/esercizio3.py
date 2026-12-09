while True:
    scelta = input("Vuoi continuare? (si/no)")
    print("Hai risposto: " + scelta)

    if scelta == "si":
        print("Continuiamo")
        break
    elif scelta == "no":
        print("Ci fermiamo")
        break
    else:
        print("Inserisci il comando corretto")