consumo = int(input("Consumo en m3: "))
if consumo <= 100:
    pago = consumo * 30
elif consumo <= 500:
    pago = 100 * 30 + (consumo - 100) * 40
elif consumo <= 1000:
    pago = 100 * 30 + 400 * 40 + (consumo - 500) * 60
else:
    pago = 100 * 30 + 400 * 40 + 500 * 60 + (consumo - 1000) * 100
print("Total a pagar:", pago)
