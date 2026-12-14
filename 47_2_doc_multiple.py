def calculate_discount(price, discount_rate):
    """
    Berechnet den Preis nach Abzug eines Rabatts.

    Diese Funktion zieht den Rabatt vom ursprünglichen Preis ab
    und gibt den neuen Preis zurück.

    Arguments:
        price (float) — der ursprüngliche Preis des Artikels
        discount_rate (float) — der Rabatt als Dezimalzahl (z. B. .20 für 20 %)

    Returns:
        float — der Preis nach dem Rabatt
    """
    return price - (price * discount_rate)


print(calculate_discount(100, .20))  # Output: 80.0
help(calculate_discount)