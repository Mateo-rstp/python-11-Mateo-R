import random
jugador1 = input("Nombre del jugador 1: ")
jugador2 = input("Nombre del jugador 2: ")
dado1 = random.randint(1, 6)
dado2 = random.randint(1, 6)
print(jugador1, "saco", dado1)
print(jugador2, "saco", dado2)
if dado1 > dado2:
    print("Gana", jugador1)
elif dado2 > dado1:
    print("Gana", jugador2)
else:
    print("Empate")
