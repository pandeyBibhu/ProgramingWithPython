mydict={"name":"Bibhu Kuamr Pandey","age":30,"sex":"Male","location":"Bihar"}
print("\n\n",mydict,"\n\n")

print("====Using the get():============")
##Using get method we retrive the value by provided key.
#We can search by key with default value if key is not available and it wont throw any error
print("\n\n")
print(mydict.get("name")),#Bibhu Kumar Pandey
print(mydict.get("state"))#None
print(mydict.get("state",0))# default value Zero
print("\n\n")

print("\n===Access using square brackets[] and get()======\n")
print("\n\n")
print(mydict["name"])#return the value=Bibhu Kumar Pandey
print(mydict.get("name"))#i will return Bibhu Kumar Pandey
print(mydict.get("state",0))#it will return defaue value passed else None
#print(mydict["state"])#It will raise the error
print("\n\n")


print("\n======KEYS()=======\n")
print(mydict.keys())
print("\n====converting into list=======\n")
key=list(mydict.keys())
print(key,type(key))

print("\n======Values()=======\n")
print(mydict.values())
value=list(mydict.values())
print(value)

salaries={"bibhu":1000,"Rahul":3000,"Samar":4000}
print(sum(salaries.values()))
