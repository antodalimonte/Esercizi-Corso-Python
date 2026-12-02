num1 = float(input("Inserisci il 1° numero: "))
num2 = float(input("Inserisci il 2° numero: "))
operatore = input("Operatore: ")

match operatore:
    case '+':
        print(f"Risultato: {num1 + num2}")
    case '-':
        print(f"Risultato: {num1 - num2}")
    case '*':
        print(f"Risultato: {num1 * num2}")
    case '/':
        if num1 == 0 or num2 == 0:
            print("Avviso: Impossibile dividere per zero!")
        else:
            print(f"Risultato: {num1 / num2}")
    case _:
        print("Errore: Operatore non valido!")