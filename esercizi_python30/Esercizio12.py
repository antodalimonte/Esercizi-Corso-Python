import random  #todo aggiungere iterazione finche utente non digita 0 2) gestire punteggi user e cpu progressivi 3) prevedere un menu di scelta: a) gioca b) statistiche c)modalita cheating d) modalita solo user e)modalita user vs user f) esci

punti_utente = 0
punti_computer = 0
pareggi = 0

punti_giocatore1 = 0
punti_giocatore2 = 0
pareggi_pvp = 0

while True:
    print("\nMenu:")
    print("a) Gioca")
    print("b) Statistiche")
    print("c) Modalita cheating")
    print("d) Modalita solo user")
    print("e) Modalita user vs user")
    print("f) Esci")

    scelta = input("Scegli: ")

    if scelta == "a":
         while True:
               print("\n1 = Sasso, 2 = Carta, 3 = Forbice, 0 = Esci")
               utente = int(input("> "))
               if utente == 0:
                  break

               computer = random.randint(1, 3)

               if computer == 1:
                  scelta_computer = "Sasso"
               elif computer == 2:
                  scelta_computer = "Carta"
               else:
                  scelta_computer = "Forbice"

               if utente == 1:
                  scelta_utente = "Sasso"
               elif utente == 2:
                  scelta_utente = "Carta"
               else:
                  scelta_utente = "Forbice"

               print(f"Il computer ha scelto: {scelta_computer}")

               if utente == computer:
                  print("Pari!")
               elif (utente == 1 and computer == 3) or (utente == 2 and computer == 1) or (utente == 3 and computer == 2):
                  print(f"Hai vinto! {scelta_utente} batte {scelta_computer}")
                  punti_utente += 1
               else:
                  print(f"Hai perso! {scelta_computer} batte {scelta_utente}")
                  punti_computer += 1

    elif scelta == "B":
        print(f"Punti User: {punti_utente}")
        print(f"Punti Computer: {punti_computer}")
        print(f"Pareggi: {pareggi}")
        print(f"Punti Giocatore 1: {punti_giocatore1}")
        print(f"Punti Giocatore 2: {punti_giocatore2}")
        print(f"Pareggi PvP: {pareggi_pvp}")

    elif scelta == "c":
        while True:
            print("\n[Cheating] 1 = Sasso, 2 = Carta, 3 = Forbice, 0 = Esci")
            utente = int(input("> "))
            if utente == 0:
                break

            if utente == 1:
                scelta_utente = "Sasso"
                scelta_computer = "Forbice"
            elif utente == 2:
                scelta_utente = "Carta"
                scelta_computer = "Sasso"
            else:
                scelta_utente = "Forbice"
                scelta_computer = "Carta"
                
            print(f"Il computer ha scelto: {scelta_computer}")
            print(f"Hai vinto {scelta_utente} batte {scelta_computer}")
            punti_utente += 1
        
    elif scelta == "d":
            while True:
                  print("\n[Solo User] 1 = Sasso, 2 = Carta, 3 = Forbice, 0 = Esci")
                  utente = int(input("> "))
                  if utente == 0:
                     break

                  if utente == 1:
                     print("Hai scelto: Sasso")
                  elif utente == 2:
                     print("Hai scelto: Carta")
                  else:
                     print("Hai scelto: Forbice")
    elif scelta == "e":
        while True:
         print("\n[User vs User] 0 = Esci")
         g1 = int(input("Giocatore 1 (1=Sasso, 2=Carta, 3=Forbice): "))
         if g1 == 0:
                break
         g2 = int(input("Giocatore 2 (1=Sasso, 2=Carta, 3=Forbice): "))
         if g2 == 0:
                break

         if(g1 == g2):
            print("Pari!")
            pareggi_pvp += 1
         elif (g1 == 1 and g2 == 3) or (g1 == 2 and g2 == 1) or (g1 == 3 and g2 == 2):
                print("Vince Giocatore 1!")
                punti_giocatore1 += 1
         else:
                print("Vince Giocatore 2!")
                punti_giocatore2 += 1
    elif scelta == "f":
        print("Arrivederci")
        break