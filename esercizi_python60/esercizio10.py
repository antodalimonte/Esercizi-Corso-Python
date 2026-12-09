campo = [
    ["X", "-", "-", "X"],
    ["-", "X", "-", "-"],
    ["X", "X", "-", "X"],
]
totale = 0

# scorre gli indici delle righe
for r in range(len(campo)):
    # conta direttamente quante "X" ci sono nella riga r
    quante_x = campo[r].count("X")
    print(f"Riga {r}: {quante_x}")
    # somma i risultati di ogni riga
    totale += quante_x

print(f"Totale: {totale}")
