num1 = int(input("Inserisci il 1° numero: "))
num2 = int(input("Inserisci il 2° numero: "))
operatore = input("Operatore: ")

if(operatore == '+'):
     risultato= num1 + num2
     print(f"Risultato: {risultato}")
elif (operatore == '-'):
     risultato= num1 - num2
     print(f"Risultato: {risultato}")
elif (operatore == '*'):
     risultato= num1 * num2
     print(f"Risultato: {risultato}")
elif (operatore == '/'):
     risultato= num1 / num2
     print(f"Risultato: {risultato}")
