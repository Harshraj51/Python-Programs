class SportsClub:
    # initialize club data
    def __init__(self):
        self.members={}

    # show main menu
    def menu(self):
        print()
        print("Sports Club App")
        print("1. Add Member")
        print("2. Update Training status")
        print("3. View Members")
        print("4. Exit")

    # add new member
    def add_member(self):
        name = input("Enter member name: ")
        sport = input("Enter sport: ")
        coach = input("Enter coach name: ")
        peroid = input("Enter training period (in months): ")
        fee = input("Enter fee: ")
        self.members[name] = {
            "sport": sport,
            "coach": coach,
            "period": peroid,
            "fee": fee,
            "status": "Not Started"
        }
        print(f"✅ Member {name} added successfully.")
    # update training status
    def update_status(self):
        name = input("Enter member name to update status: ")
        if name in self.members:
            status = input("Enter new training status (Not Started/In Progress/Completed): ")
            self.members[name]["status"] = status
            print(f"✅ Status for {name} updated to {status}.")
        else:
            print("❌ Member not found.") 
    # view all members
    def view_members(self):
        if not self.members:
            print("No members found.")
            return
        print("Members List:")
        for name, m in self.members.items():
            print(f"""Name: {name}
Sport: {m['sport']}
Coach: {m['coach']}
Period: {m['period']} months
Fee: ${m['fee']}
Status: {m['status']}
-------------------------""")
    # run the app
    def run(self):
        while True:
            self.menu()
            choice = input("Enter your choice: ")
            if choice == '1':
                self.add_member()
            elif choice == '2':
                self.update_status()
            elif choice == '3':
                self.view_members()
            elif choice == '4':
                print("Exiting Sports Club App. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
    
   
# start the app

SportsClub().run()