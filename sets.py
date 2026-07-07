#        Star pattern# 
# def star(n):
'''def star(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)

star(7)'''
# A B B B 
# A B B B
# A B B B
# A B B B
# A B B B                     
for i in range(5):
    print("A", end=" ")  # Print "A" without a newline
    for j in range(3):
        print("B", end=" ")

    print()  # To move to the next line after inner loop
       
# *
# * *
# * * *
# * * * *
# * * * * *
# * * * * * *
# * * * * * * *
for n in range(7):
    for i in range(n + 1):
        print("*", end=" ")
    print()  # Move to the next line after each rowṇ


   












# def fun(x, y, z=0):
#     print(x,y,z)

# def add(*g):
#     print(len(g))
#     print(sum(g))
#     print("avg:", sum(g)/len(g))
# fun(z=1,y= 2, x=3)
# add(1, 2, 3, 4, 5)
