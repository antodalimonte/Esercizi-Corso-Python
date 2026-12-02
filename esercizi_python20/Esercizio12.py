nome_p1 = "Prodotto 1"
prezzo_p1 = 1.50

nome_p2 = "Prodotto 2"
prezzo_p2 = 1.20

nome_p3 = "Prodotto 3"
prezzo_p3 = 2.80

#iva a 22%
totale_iva = (prezzo_p1 + prezzo_p2 + prezzo_p3) * 1.22

print("-------SCONTRINO-------")
print(f"{nome_p1:<20}{prezzo_p1:>8.2f}")
print(f"{nome_p2:<20}{prezzo_p2:>8.2f}")
print(f"{nome_p3:<20}{prezzo_p3:>8.2f}")
print("-----------------------")
print(f"{'TOTALE':<20}{totale_iva:>8.2f}")