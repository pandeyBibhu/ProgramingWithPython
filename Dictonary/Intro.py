#Dictonary is lection data type which is use to store the multiple types of item
#Using key-pair structure.
#In Dictonary we can access items on basiis of key not with index like list,tuple,set
print("Creating Dictonary")
dict1={"name":"Bibhu","age":"20","number":"123456789"}
print(dict1)

print("Accessing the dictonary")
print(dict1["name"])
print(dict1["age"])
print(dict1["number"])

print("Dictonary doesnt allow duplicate key")
customer={"name":"Bibhu","name":"jayant","age":30,"address":"Bihar"}
print(customer)
print("\ndictonary allow duplicate values\n")
employee={"name":"apple","name":"orange","price":"30","amount":30}
print(employee,"\n")

print("\n=======Create dictonary {}============\n")
mydict={};
print(mydict,type(mydict))

print("\n========create dictonary using constructor()=============\n")
mydict2=dict(name="bibhu",id=101,address="Bangalore")
print(mydict2,type(mydict2))

print("\n======Usng list of tuples===========\n")
mylist=[("id",101),("name","Bibhu"),("address","Patna")]
mydict3=dict(mylist)
print(mydict3,type(mydict3))

print("\n=============ZIP============\n")
##Using zip function we create and dictonary from multiple iterable
keys=["name","age","address"]
values=["Chandan",20,"Patna"]
employee=dict(zip(keys,values))
print(employee)


print("\n======Using FROMKEYS===========\n")
keys=["name","age","number"]
employee1=dict.fromkeys(keys,None)
print(employee1,type(employee1))



