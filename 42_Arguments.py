def greet(name):
    print("Hello, " + name)

greet("Alice")

#mehrere argumente

def add(a, b):
    print(a+b)

add(34,8)

def do_math(a, b=1, c=2, d=3):
    result = a + b + c + d
    print("Sum is: " + str(result))

do_math(1)
do_math(10,20,30,40)

def return_two_things(a, b):
    result1 = a + b
    result2 = a - b
    return result1, result2
print(return_two_things(5, 6))

#diff data types
def person_info(name, phone, address, age):
    print(name)
    print("Phone: " + phone)
    print("Address: " + address)
    print("Age: " + str(age))

person_info("Alice", "1234567", "123 qwer", 29)

person_info(name="Alita", phone="98765432", address="6654 qwer", age=98)

person_info(age=34, phone="1234567", name="Alina", address="123 qwer")