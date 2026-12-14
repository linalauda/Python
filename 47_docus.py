#1. Kommentare (#)

def get_sales_tax(item_price, tax_rate):
    # Gibt die Steuer für den Kauf eines Artikels zurück
    # tax_rate z. B. .07
    tax = item_price * tax_rate
    return tax

#2. Gute Namen + Kommentare
# schwer lesbar
def do_math(a, b):
    c = a * b
    return c

#3. Docstrings ("""...""")
def add_two_numbers(a, b):
    """
    Adds two numbers together and returns the result.
    """
    return a + b


#4. help() – der Clou

help(add_two_numbers)
# Help on function add_two_numbers in module __main__:
# add_two_numbers(a, b)
#     Adds two numbers together and returns the result.