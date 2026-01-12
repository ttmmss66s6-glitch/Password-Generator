names=input("Enter the first and last name of your friends sepaeated by a comma:")
names2=names.split(", ")
nnaa=[]
for i in names2:
    naaa=i.split() 
    print(naaa)
    first_name=naaa[0]
    last_name=naaa[1]
    #لفصل الاسم الاول عن الاسم الثاني من كل قائمة 
    first_initial=first_name[0]#لاخذ الحرف  الاول من الاسم الاول 
    last_initial=last_name[0]#لاخذ الحرف الاول من الاسم الثاني 
    abb=first_initial+"." +last_initial+"."
    nnaa.append(abb)

print("Abbreviated Names:")
for x in nnaa:
    print(x)