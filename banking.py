def show_balance(balance):
    print (f"your balance is ₹ {balance:.2f}")
def deposit(balance):
     x=float(input("Enter Deposite Amount:"))
     if x < 0:
         print("That is not a valid amount ")
         return 0
     else:
          return x
    
    
def withdraw(balance):
      x=float(input("Enter withdraw Amount:"))
      if x > balance:
         print("Insuffucuent funds")
         return 0
      elif x<0:
        print("Amount must be greater than 0")
        return 0
      else:
          return x
    
def main():
    balance = 0
    is_running = True

    while (is_running):
        print("Banking Program")
        print("1.Show Balance")
        print("2.Deposite")
        print("3.Withdraw")
        print("4.Exit")

        choice = input(" Enter you choice (1-4): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
              balance += deposit(balance)

        elif choice == '3':
             balance -=  withdraw(balance)

        elif choice == '4':
            is_running = False

        else :
            print("That is not a valid choice")

    print("Thank you! have a nice day!")

if __name__ == '__main__':
    main()  
        
