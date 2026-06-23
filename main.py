# =========================
#Un nombre premier est un entier naturel qui admet
#deux diviseurs distincts entiers et positifs 1 et lui-même.
# =========================


# Parcourt tous les nombres de 2 à 1000
for nombre in range(2,1001):
       est_premier = True

       #on cherche un diviseur
       for i in range (2,nombre):

          if nombre % i == 0:
                   est_premier = False

            if est_premier:
                   print(n)


nombre= range(2,1000)

print(nombres)

for i in :
    print(i)

    nombre % !=0

    if i == nombre = True


#
# print("Nombre premier")
#
# nb = int(input("enter a nombre: "))
#
# i = 0
# while i < 1000 :
#     i += 1;
#     print(i, "/", nb, "=", i * nb)


nombre = input('Écris un nombre entier positif : ')
nombre = int(nombre)
print('Le programme est en train de vérifier si ce nombre est premier...')
i = 2

while nombre% i!=0 :
    nombre = nombre - i
while i < nombre and nombre % i != 0 :

    i = i + 1

if i == nombre :

    print('Le nombre', nombre, 'est premier')

else :

    print('Ce n\'est pas un nombre premier.')




