lst1=["Electronic",[]]
lst2=["Clothing",[]]
lst3=["Food",[]]
new_list=[]
new_list.extend([lst1,lst2,lst3])
print(new_list)
lst1[1].extend(["Mobile", "Laptop"])
lst2[1].extend(["Skirt", "Jeans"])
lst3[1].extend(["Burger", "Pizza"])
new_list2= []
new_list2.extend([lst1, lst2, lst3])
print(new_list2)
c=0
for i in new_list2:
    for e in i[1]:
        c+=1
print("Total number of elements in list=",c)
Electronics=["Mobile", "Laptop"]
Clothing=["Skirt", "Jeans"]
Food=["burger","pizza"]
def move_item(item,from_list,to_list):
    if item in from_list:
        from_list.remove(item)
        to_list.append(item)
        print(f"{item} moved successfully!")
    else:
        print(f"{item} not found in your list!")
move_item()        

   


                
