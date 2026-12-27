print("======Creating set using {}=========")
myset={"Bibhu","Richa","Jayant","Niti","Akhileshwar","Sandhya","Bibhu","Richa"}
print(myset," ",type(myset))

print("\n====Create set using SET() constructor======\n")

set2=set([10,20,30,40,50,40,30,20])
print(set2)

print("\n=====Create an empty set======\n")
set3=set();
set3.add(10)
set3.add(20)
set3.add(30)
set3.add(30)
print(set3)

print("\n====Creating set using Tuple=====\n")
set4={(10,20),(30,40),(10,30)}
print(set4)

print("\n=====Accessing Set elements======\n")
# print(set4[1])
#Set elements cannot be access using index
#to access the set elements we can use for loop or enumerate
for value in set4:
    print(value)
for index,value in set4:
    print(index,"=",value)

print("\n=====Membershipt operator========\n")
print(10 in set3)
print(50 not in set3)