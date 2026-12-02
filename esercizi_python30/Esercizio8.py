nome_utente = input("Inserisci un nome utente: ")
if (nome_utente == "Admin"):

    for i in range(3):
       password = input("Inserisci la password: ")
       if (password == "Python"):
        print("Benvenuto!")
        break
       elif (password == ""):
        print("Annullato")
        break
    else:
        print("Password errata!")
elif (nome_utente == ""):
    print("Annullato")
else:
    print("Utente sconosciuto")