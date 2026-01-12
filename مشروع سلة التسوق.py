ss=[]
mm=[]
print("****Welconr to ishop calcrlator****")
itmes=int(input("How many items are there in your asket today?\n"))
print("let's get to counting them....")
for l in range(0,itmes):
    ask1=input(f"Please tell ne the name of the item numger {l+1}\n")
    ss.append(ask1)
    ask2=int(input(f"what is the price of {ask1}\n"))
    mm.append(ask2)
tktk=input("Do you like to see your entire basket items?\n")
if tktk.lower()=="yes":
    print(ss)
tktk2=input("Would you like to see how much it'll cost?\n")
if tktk2.lower()=="yes":
    print(sum(mm))