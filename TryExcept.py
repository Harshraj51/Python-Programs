try:
    x = int(input("Enter a number: "))
    print(f"You entered: {x}")
    y= int(input("Enter another number: "))
    print(f"You entered: {y}")
    print(f"division result: {x/y}")
except ValueError as e:
    print("Value error, plz enter int.", e)
except ZeroDivisionError as e:
    print("Division by zero is not allowed.", e)
finally:
    print("Execution completed.\3")       
print ("End of program.")
print("-----------------------New code here -----------------------")

'''Bank of India'''
print("Welcome to Bank of India")
cr= 10000
while True:
    try:
        amt = int(input("Enter amount to withdraw: "))
        if amt <= 0:
            raise ValueError("Amount must be positive.")
        if amt > cr:
            raise ValueError("Insufficient funds.")
        cr -= amt
        print(f"Withdrawal successful! New balance: {cr}")
    except ValueError as e:
        print("Error:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)
    finally:
        cont = input("Do you want to continue? (yes/no): ").strip().lower()
        if cont != 'yes':
            break
        else:
            print("Continuing with the next transaction...")        
print("Thank you for using Bank of India!")
