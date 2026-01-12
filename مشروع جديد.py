ask=input("enter your tasds for todat saparated by a comma:")
asking=ask.split(" ,")
done_tasks=[]
ongoing_tasks=[]
for ttmm in asking:
    print("\n"+ttmm+"\n")
    ask2=input(f"Did you finish {ttmm}alredy?")
    if ask2.lower()=="yes":
        print("nice job")
        done_tasks.append(ttmm)
    else:
        print("try not to put it off")
        print("-------------")
        ongoing_tasks.append(ttmm)
sss=input("Do you want to see your today's progress? (yes,no)")
if sss=="yes":
    print(f"        *******Done Tasks*******\n{done_tasks}")
    print(f"        *******Onging Tasks********\n{ongoing_tasks}")
else:
    print(";lese hit enter to exit")





