def e_primo(n):
    if n <= 1:
        return False
    for divisore in range(2, n):
        if n % divisore == 0:
            return False
    return True

def stampa(n):
    #contenitore dei numeri primi in una riga
    riga = ""
    for numero in range(1, n + 1):
        if e_primo(numero):
            riga += str(numero) + "  "
    return print(riga)

stampa(30)