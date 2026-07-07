x,y,z=[eval(i) for i in (input("Enter 3 number ").split( ))]
print("x:", x,type(x))
print("y:", y,type(y))
print("z:", z,type(z))





# x = eval(input("Enter first: "))
# y = eval(input("Enter sec: "))
# x,y= y,x
# print("x:", x)
# print("y:", y)
# x,y,z=[eval(i) for i  in input("Enter 3 number ").split( )]
# print("x:", x,type(x))
# print("y:", y,type(y))  
# print("z:", z,type(z))

# import time
# def timer(func):

#     def wrapper(*args, **kwargs):
#         start_time = time.time()
#         result = func(*args, **kwargs)
#         end_time = time.time()
#         print(f"Function '{func.__name__}' executed in {end_time - start_time:.4f} seconds")
#         if result is not None:  # Check if the function returns a value
#             print(f"Result: {result}")  
#         else:
#             print("Function returned None")
#         result=func(*args, **kwargs)
#         return result
#     return wrapper
# @timer
# def add(a, b):
#     time.sleep(2)
#     return a + b

# add(5, 3)
 
# def greet(name,greeting="Hello"):
#     print(f"{greeting},{name}!")

# greet("king")


# def print_details(**details):
#     for key, value in details.items():
#         print(f"{key}: {value}")

# # Calling the function with arbitrary keyword arguments
# print_details(name="Eve", age=40, profession="Engineer")
# print_details(product="Laptop", price=1200, brand="TechCo", color="Silver")


# def div(a,b):
#     try: 
#      return a/b
#     except ZeroDivisionError as e:
#         return "Division by zero is not allowed."

# print(div(10,0))


















# for i in range(1,5):
#     for j in range(1,8):
#         if j>=(5-i) and j<=(3+i):
#             print("*", end="")
#         else:   
#             print(" ", end="")
#     print()

# n=int(input("Enter a number: "))
# for i in range(2,n):
#     if(n%i==0):
#         print(n, "is not a prime number")
#         break
# else:
#     print(n, "is a prime number")

# flag=0
# for i in range(2,n):
#     if(n%i==0):
#         flag=1
#         break
# if flag==1:
#     print(n, "is not a prime number")
# else:
#     print(n, "is a prime number")
# prime_numbers = []
# for i in range(1,101):
#     for j in range(2,i):
#         if(i%j==0):
#             break
#     else:
#         prime_numbers.append(i)
# print("Prime numbers from 1 to 100 are:", prime_numbers)
# print(len(prime_numbers), "prime numbers found in the range 1 to 100.")      