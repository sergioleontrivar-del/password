import random

carac= "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
lon=int(input("Escribe la longitud de la contraseña"))
contra= ""

for i in range(lon):
    caracteres = random.choice(carac)
    contra += caracteres
print("tu contraseña es la siguiente",contra)
