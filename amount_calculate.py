print("--------------------------------------------------Wel-Come---------------------------------------------------------")
add=0
is_rununig=True
while(is_rununig):
    print("Enter choice")
    print("1 : add ")
    print("2:total")
    print("3:Exit")
    i=input("Enter your choice")
    if(i=='1'):
        a=int(input("Enter amount"))
        add=add+a
        print("amount add successfuly ")

    elif(i=='2'):
        print(add)
        print(f"current amount {add}")
    elif(i=='3'):
        print(f"Your total amount is {add} ")
        is_rununig=False
