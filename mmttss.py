nambrs=input("Enter a nambrs :")

uu=[]
for i in nambrs:
    if i>"5":
        uu.append(i)
    
print(f"the nambrs bag of 5 is {uu}")
jj=int(sum(uu))
if jj> 15:
    print("yeeeeees")