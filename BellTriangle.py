l1=[1]
l2=[]

for row in range(1, 1+int(input ("Enter number of rows "))):
    l2.append(l1[-1])
    for e in l1:
        l2.append(e+l2[-1])
    print(l1)
    l1=list(l2)
    l2.clear()
   
