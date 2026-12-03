def in_fahrenheit(celsius):
    return (celsius * 9 / 5 + 32)

def tabella(da, a, passo=20):
    for gradi in range(da, a + 1, passo):
        print(f"{gradi}°C = {in_fahrenheit(gradi)}°F")

tabella(0, 100)
tabella(-10, 10, passo=10)