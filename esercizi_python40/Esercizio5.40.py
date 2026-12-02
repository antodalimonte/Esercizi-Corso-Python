while True:
    voto = float(input("Inserisci un voto da 0 a 10: "))
    if 0 <= voto <= 10:
        break
    print("Voto non valido!")

print(f"Voto registrato: {voto}")