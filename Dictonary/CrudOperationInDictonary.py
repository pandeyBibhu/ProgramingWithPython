##CRUD stands for Create,read Update and Delete
print("=====Creating the dictonary======")
mydict={"name":"Bibhu","age":20,"address":"Bihar"}
print(mydict)

print("\n======Reading the dictonary========\n")
print(mydict["name"])
print(mydict["age"])
print(mydict["address"])

print("\n======Adding the element=======\n")
mydict["department"]="Engineering"
mydict["Designation"]="Team Lead"
print("\n",mydict,"\n")

print("\n=====updating an existing element=======\n")
mydict["name"]="Jayant Pandey"
print("\n",mydict,"\n")

print("\n====Deleting Element========\n")
del mydict["Designation"]
print("\n",mydict,"\n")