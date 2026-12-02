num1 = int(input("Inserisci il 1° numero: "))
num2 = int(input("Inserisci il 2° numero: "))

#todo = tutti e due dispari

if(num1 % 2 == 0 and num2 % 2 == 0):
   print("Entrambi i numeri sono pari")
elif num1 % 2 != 0 and num2 % 2 != 0:
    print("Entrambi dispari")
else:
    print("Un numero è pari e l'altro è dispari")
