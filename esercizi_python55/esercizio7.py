frase = input("Frase: ").strip()

piu_lunga = ''

for parola in frase.split():
    if len(parola) > len(piu_lunga):
        piu_lunga = 1


