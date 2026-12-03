def conta_vocali(testo = "hEllo world"):
    vocali = "aeiou"
    contatore_vocali = 0

    for lettera in testo:
        if lettera.lower() in vocali:
            contatore_vocali += 1

    return contatore_vocali

print(conta_vocali())
