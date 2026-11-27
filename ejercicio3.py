precio = 3200000

# Febrero (8% de descuento)
precio_febrero = precio - precio * 8 / 100
print("Precio en febrero:", precio_febrero)

tio_feb = precio_febrero * 20 / 100
hugo_feb = precio_febrero * 50 / 100
paco_feb = precio_febrero * 17 / 100
luis_feb = precio_febrero * 13 / 100
print("Febrero - Tio Rico:", tio_feb, "Hugo:", hugo_feb, "Paco:", paco_feb, "Luis:", luis_feb)

# Marzo (sin descuento)
tio_mar = precio * 20 / 100
hugo_mar = precio * 50 / 100
paco_mar = precio * 17 / 100
luis_mar = precio * 13 / 100
print("Marzo - Tio Rico:", tio_mar, "Hugo:", hugo_mar, "Paco:", paco_mar, "Luis:", luis_mar)

# Tio Rico da 1.500.000 el 25 de febrero
cada_sobrino = (precio_febrero - 1500000) / 3
print("Cada sobrino debe poner:", round(cada_sobrino, 2))
