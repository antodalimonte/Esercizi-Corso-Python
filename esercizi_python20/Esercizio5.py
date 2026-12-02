nome = input("Nome: ")
cognome = input("Cognome: ")
anno_nascita = int(input("Anno di nascita: "))
città = input("Città: ")

eta = 2026 - anno_nascita
print("-----CARTA D'IDENTITA-----")
print(f"Nome:    {nome} {cognome}")
print(f"Età:     {eta}")
print(f"Città:   {città}")