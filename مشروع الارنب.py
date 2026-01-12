llis1=['🌿','🌿','🌿']
llist2=['🌿','🌿','🌿']
llist3=['🌿','🌿','🌿']
print(f"welcome to place the rabbit\n{llis1}\n{llist2}\n{llist3}")
nnm=int(input("where should the rabbit go?🐇\n please choose a row and a column"))
if nnm==11:
   llis1.remove(llis1[0])
   llis1.insert(0,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==12:
   llis1.remove(llis1[1])
   llis1.insert(1,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==13:
   llis1.remove(llis1[2])
   llis1.insert(2,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==21:
   llist2.remove(llist2[0])
   llist2.insert(0,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==22:
   llist2.remove(llist2[1])
   llist2.insert(1,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==23:
   llist2.remove(llist2[2])
   llist2.insert(2,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==31:
   llist3.remove(llist3[0])
   llist3.insert(0,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==32:
   llist3.remove(llist3[1])
   llist3.insert(1,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
elif nnm==33:
   llist3.remove(llist3[2])
   llist3.insert(2,'🐇')
   print(f"success.....\n{llis1}\n{llist2}\n{llist3}")
else:
   print("write the correct column and row number")

   