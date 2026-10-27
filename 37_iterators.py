my_list = [2, 4, 6, 8, 10, 45 , 67]
#my_iter = iter(my_list) #create iterator

"""print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))"""
#print(next(my_iter))

for x in my_list:
    print(x)

my_num = int(input()) 
if my_num < 0: print(-1) 
elif my_num > 0: print(+1) 
else: print(0)