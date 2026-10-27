def my_func():
    local_var = "ich existiere nur hier local"
    print(local_var)

my_func()


x = "ich existiere überall global"
print(x)

def my_func2():
    global x
    x = "ich existiere überall global und wurde verändert"
    print(x)

my_func2()