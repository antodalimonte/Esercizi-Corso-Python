
ore_lavorate = float(input("Ore lavorate: "))
paga_oraria = float(input("Paga oraria: "))

if (ore_lavorate > 40):
    ore_straordinario = ore_lavorate - 40
    retribuzione = (40 * paga_oraria) + (ore_straordinario * paga_oraria * 1.5)
else:
    # Se le ore sono 40 o meno, paga normale
    retribuzione = ore_lavorate * paga_oraria

print(f"Retribuzione: {retribuzione}")