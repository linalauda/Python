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