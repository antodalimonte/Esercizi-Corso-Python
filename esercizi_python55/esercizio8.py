frase = input("Frase: ").strip()
parola_vietata = input("Parola vietata: ").strip()

sostituzioni = frase.count(parola_vietata)
print(frase.replace(parola_vietata, '*' + len(parola_vietata)))
print(f"Sostituzioni: {sostituzioni}")
