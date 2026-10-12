zuweisung = 5
print(zuweisung)

zuweisung += 7
print(zuweisung)

zuweisung -= 9
print(zuweisung)

zuweisung *= 2
print(zuweisung)

zuweisung /= 2
print(zuweisung)


zuweisung = 10
print(zuweisung)

zuweisung //= 2
print(zuweisung)

zuweisung %= 2
print(zuweisung)

# 7. Modulo und Zuweisung (%=)
punkte = 19
punkte %= 4     # entspricht: punkte = punkte % 5
print(punkte)   # 2   (nur der Rest bleibt übrig)

potenz = 3
potenz **= 2    # entspricht: potenz = potenz ** 2
print(potenz)    # 9   (3 hoch 2 = 9)


#Chained Assignment 06.10
a = b = c = 50
print(a, b, c)

#input 
#print('Wann hast du Geburtstag?')

#geburtstag = input()

#print("Dein Geburtstag ist am " + geburtstag)
#print("Dein Geburtstag ist am", geburtstag)

#value = input("Gib eine Zahl ein: ")
#print("Du hast die Zahl", value, "eingegeben.")

#print("try again: ")
#my_var = input()
#print("du hast eigegeben: ", my_var)