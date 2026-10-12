punkte = 10
punkte += 5      # dasselbe wie: punkte = punkte + 5
print(punkte)    # → 15


leben = 3
leben -= 1       # dasselbe wie: leben = leben - 1
print(leben)     # → 2

preis = 20
preis *= 2       # dasselbe wie: preis = preis * 2
print(preis)     # → 40

wert = 100
wert /= 4        # dasselbe wie: wert = wert / 4
print(wert)      # → 25.0

basis = 3
basis **= 3      # dasselbe wie: basis = basis ** 3  (3 hoch 3)
print(basis)     # → 27

#2 ** 2 * 3 / 4 + 6 - 7 


# PEMDAS Beispiel in Python
# ===============================

# Beispiel 1: Ohne Klammern
# Reihenfolge: erst ** , dann *, dann /, dann +, dann -
ergebnis1 = 2 ** 2 * 3 / 4 + 6 - 7
print("Beispiel 1 (ohne Klammern):", ergebnis1)
# Schritt für Schritt:
# 2 ** 2 = 4
# 4 * 3  = 12
# 12 / 4 = 3.0
# 3.0 + 6 = 9.0
# 9.0 - 7 = 2.0  → Ergebnis: 2.0

# Beispiel 2: Mit Klammern am Ende
# Klammern zuerst!
ergebnis2 = 2 ** 2 * 3 / (4 + 6 - 7)
print("Beispiel 2 (Klammern am Ende):", ergebnis2)
# Schritt für Schritt:
# (4 + 6 - 7) = 3
# 2 ** 2 = 4
# 4 * 3  = 12
# 12 / 3 = 4.0  → Ergebnis: 4.0

# Beispiel 3: Mit Klammern am Anfang
ergebnis3 = 2 ** (2 * 3) / 4 + 6 - 7
print("Beispiel 3 (Klammern am Anfang):", ergebnis3)
# Schritt für Schritt:
# (2 * 3) = 6
# 2 ** 6  = 64
# 64 / 4  = 16.0
# 16.0 + 6 = 22.0
# 22.0 - 7 = 15.0  → Ergebnis: 15.0

print()
print("Gleicher Ausdruck – 3 verschiedene Ergebnisse!")
print("Je nachdem, wo die Klammern stehen, ändert sich alles.")

        