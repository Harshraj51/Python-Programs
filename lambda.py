# def square(num):
#     return num * num
# def cube(num):
#     return num ** 3
# def mylist_tranform(mylist, transform_item):
#     y=transform_item(mylist[0])
#     z=transform_item(mylist[1])
#     return  y,z
# mylist = [10,20]
# print(mylist_tranform(mylist, square))
# print(mylist_tranform(mylist, cube))
# # Output:
# # (100, 400)
# # (1000, 8000)
# # Compare this snippet from lambda.py:
# print(mylist_tranform(mylist, lambda x: x * x))
# print(mylist_tranform(mylist, lambda x: x ** 3))
# # Output:
# # (100, 400)
# # (1000, 8000)
print((lambda x: x * x)(5))