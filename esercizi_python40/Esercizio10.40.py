n = int(input("Inserisci un numero: "))

if n < 2:
    print(f"{n} non è un numero primo.")
else:
    for divisore in range(2, n):
        if n % divisore == 0:
            print(f"{n} non è un numero primo (è divisibile per {divisore}).")
            break
    else:
        print(f"{n} è un numero primo")