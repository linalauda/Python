"""value = int(input())
value == 10
print("You entered 10!")"""


#Syntaxfehler
"""zahl = 5
if zahl > 3
    print("Die Zahl ist größer als 3.")"""

#Laufzeitfehler
"""zahlen = [10, 20, 30]
index = 5
print(zahlen[index])"""

"""def durchschnitt(werte):
    summe = 0
    for wert in werte:
        summe += wert
    return summe / (len(werte) - 1)

noten = [2, 3, 1, 4]
print("Durchschnitt:", durchschnitt(noten))"""


from cmd import PROMPT


def durchschnitt(werte):
    summe = 0
    for wert in werte:
        summe += wert
    return summe / len(werte)

noten = [2, 3, 1, 4]
print("Durchschnitt:", durchschnitt(noten))

