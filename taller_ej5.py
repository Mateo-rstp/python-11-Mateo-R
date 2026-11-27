temporada = input("Temporada (alta/baja): ")
tiquete = input("Tiquete (1 = hasta 8 atracciones, 2 = todas): ")
personas = int(input("Cantidad de personas: "))
if temporada == "alta" and tiquete == "1":
    precio = 22000
elif temporada == "alta" and tiquete == "2":
    precio = 49000
elif temporada == "baja" and tiquete == "1":
    precio = 20000
else:
    precio = 45000
base = precio * personas
total = base + base * 6 / 100
print("Valor base:", base)
print("Total a pagar:", total)
