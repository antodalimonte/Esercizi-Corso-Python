altezza = int(input("Inserisci l'altezza: "))

for riga in range(1,altezza + 1):
    spazi = " " * (altezza - riga)
    asterischi = "*" * (2 * riga - 1)
    print(spazi + asterischi)