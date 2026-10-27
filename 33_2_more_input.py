"""my_string = input()

my_int = input()

my_float = input()

type(my_string)


type(my_int)

type(my_float)"""


while True:
    eingabe = input("Bitte eine Zahl eingeben: ")
    if eingabe.isdigit():
        zahl = int(eingabe)
        break
    print("Das ist keine gültige Zahl. Versuch es nochmal.")

print("Du hast eingegeben:", zahl)


while True:
    eingabe = input("Bitte deinen Vornamen eingeben: ")
    if eingabe.isalpha():
        break
    print("Bitte nur Buchstaben verwenden.")

print("Hallo", eingabe)

