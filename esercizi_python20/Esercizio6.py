totale = float(input("Totale: "))
pagato = float(input("Pagato: "))

resto = pagato - totale
resto_arrotondato = round(resto,2)
print(f"Resto_arrotondato: {resto_arrotondato:.2f} euro")
print(f"Resto: {resto:.2f} euro")