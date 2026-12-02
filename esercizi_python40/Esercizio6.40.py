frase = input("Inserisci una frase: ")

conteggio = 0

for carattere in frase:
    if carattere == "a" or carattere == "e" or carattere == "i" or carattere == "o" or carattere == "u":
        conteggio += 1

print(f"Vocali trovate: {conteggio}")