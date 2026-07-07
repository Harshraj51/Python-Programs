import random



''' 
1 for snake
-1 for water 
0 for gun

'''

coputer = random.choice([-1, 0, 1])
youstr=(input("Enter you choice: "))
youDict ={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"gun"}

you =youDict[youstr]

print(f"you choose {reverseDict[you]}\n computer chose {reverseDict[coputer]} ")

if( coputer==-1 and you ==1 ):
    print("You win")
elif( coputer==-1 and you ==0 ):
    print("You lose")
elif( coputer==-1 and you == -1 ): 
    print("Drow") 

elif( coputer==1 and you ==1):
    print("Drow") 
elif( coputer==1 and you==0 ):
     print("you win")
elif( coputer==1 and you==-1):
     print("you lose")
elif( coputer==0 and you==1):
       print("You lose")
elif( coputer==0 and you==0):
     print("Drow") 
elif( coputer==0 and you== -1):
      print("You win")