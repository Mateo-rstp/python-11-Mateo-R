valor = int(input("Valor de la transaccion: "))
billetes10000 = valor // 10000
valor = valor % 10000
billetes5000 = valor // 5000
valor = valor % 5000
billetes2000 = valor // 2000
valor = valor % 2000
billetes1000 = valor // 1000
print("Billetes de $10.000:", billetes10000)
print("Billetes de $5.000:", billetes5000)
print("Billetes de $2.000:", billetes2000)
print("Billetes de $1.000:", billetes1000)
