piso = int(input("A que piso va? "))
if piso > 20:
    print("Ascensor 1")
elif piso % 3 == 0 or piso == 19:
    print("Ascensor 2")
elif piso == 1 or piso == 2:
    print("Use las escaleras")
else:
    print("Ascensor 3")
