def versa(saldo, importo):
    return saldo + importo

def preleva(saldo, importo):
    if importo > saldo:
        print("Saldo insufficiente!")
        return saldo
    else:
        return saldo - importo

def main():
    saldo = 100
    while True:
        print("1 - Saldo")
        print("2 - Versa")
        print("3 - Preleva")
        print("0 - Esci")
        scelta = int(input("Scelta: "))

        if scelta == 1:
            print(f"Saldo: {saldo} euro")
        elif scelta == 2:
            importo = int(input("Importo da versare: "))
            saldo = versa(saldo, importo)
            print(f"Saldo aggiornato: {saldo} euro")
        elif scelta == 3:
            importo = int(input("Importo: "))
            saldo = preleva(saldo, importo)
            print(f"Saldo aggiornato: {saldo} euro")
        elif scelta == 0:
            print("Arrivederci")
            break

main()