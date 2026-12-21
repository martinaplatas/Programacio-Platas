nom = input("Nom:")
Entrades = int(input("Quantes entrades vols?"))
Preu = int(input("Preu de l'entrada:"))
Total = Entrades * Preu
if Entrades >= 4:
   Total = Total-5
   print("Descompte aplicat!")
else:
    print("Sense descompte.")
print( "Hola", nom, "el total a pagar és:", Total)
