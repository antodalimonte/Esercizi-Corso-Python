def chiedi_numero(messaggio, minimo, massimo):
    while True:
        valore =int(input(messaggio))
        if minimo <= valore <= massimo:
            return valore
        print("Fuori intervallo, riprova")

voto = chiedi_numero("Inserisci un voto tra 1 e 10: ", 1, 10)
eta = chiedi_numero("Inserisci la tua età tra 0 e 120: ", 0, 120)

print(f"Il voto inserito è: {voto}")
print(f"L'età inserita è: {eta}")