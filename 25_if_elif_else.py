age = int(input("Wie alt bist du: "))

if age < 12:
    print("Du bist ein Kind.")
elif age < 18:
    print("Du bist ein Teenager.")
elif age < 65:
    print("Du bist ein Erwachsener.")
else:
    print("Du bist ein Senior.")


x = 30
y = 12

if x > 10:
    print("x ist größer als 10.")
else:
    print("x ist nicht größer als 10.")

age = 20

if age >= 18:
    print("Du bist volljährig.")
else:
    print("Du bist minderjährig.")


my_number = int(input())
if my_number <  0:
    print("Die Zahl ist negative.")
elif my_number == 0:
    print("Die Zahl ist null.")
else:
    print("Die Zahl ist positiv.")
    print("Danke fürs Mitmachen!")

password = "StrongPass123!"

length = len(password)

if length < 4:
    print("Passwort ist sehr schwach.")
elif length < 8:
    print("Passwort ist schwach.")
elif length < 12:
    print("Passwort ist mittel.")
elif length < 16:
    print("Passwort ist stark.")
else:
    print("Passwort ist sehr stark.")
