secreta = ["R", "V", "B", "G"]
intent = []

for i in range(4):
    lletra = input("Introdueix una lletra (R, V, B, G):")
    intent.append(lletra)

print ("El teu intent:", intent)
if intent == secreta: 
    print("Molt bé! Has encertat la combinació secreta!")
else: 
    print("No coincideix amb la secreta.")
    
