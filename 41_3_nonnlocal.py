x = 10  # global

def meine_funktion():
    x = 10
    print("in meine_funktion, x= " + str(x)) #10

    def my_nested_function():
        nonlocal x
        x = 100
        print("in my_nested_function, x= " + str(x)) #100

    my_nested_function()
    print("in meine_funktion, x= " + str(x)) #100

meine_funktion()
print("in the global scope, x= " + str(x)) #10