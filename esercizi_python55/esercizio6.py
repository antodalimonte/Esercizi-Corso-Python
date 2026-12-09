frase = input("Frase: ")

vocali = 0
consonanti = 0
spazio = 0

for i in frase.lower:
    if i in "aeiou":
        vocali += 1
    elif i != " ":
        spazi += 1
    else:
        consonanti += 1

print(f"Vocali: {vocali}")
print(f"Consonanti: {consonanti}")
print(f"Spazi: {spazi}")