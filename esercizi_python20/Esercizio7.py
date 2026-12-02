secondi_totali = int(input("Inserisci i secondi: "))

ore = secondi_totali // 3600
resto_secondi = secondi_totali % 3600
minuti = resto_secondi // 60
secondi = resto_secondi % 60

print(f"{ore} ore, {minuti} minuti, {secondi} secondi")