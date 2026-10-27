"""print("enter a number:")
my_number = input()
if int(my_number) < 10:
    print("your number is less than 10")
    print(my_number)
elif int(my_number) == 10:
    print("your number is equal to 10")
    print(my_number)
else:
    print("your number is greater than to 10")
    print(my_number)
print("we are done")"""

punktzahl = int(input("Bitte die Punktzahl eingeben: "))


if punktzahl >= 95:
    print("Note: 1  Ausgezeichnet")
elif punktzahl >= 85:
    print("Note: 2  Sehr gut")
elif punktzahl >= 75:
    print("Note: 3  Gut")        # ← das wird ausgegeben
elif punktzahl >= 60:
    print("Note: 4  Befriedigend")
elif punktzahl >= 50:
    print("Note: 5  Ausreichend")
else:
    print("Note: 6  Nicht bestanden")