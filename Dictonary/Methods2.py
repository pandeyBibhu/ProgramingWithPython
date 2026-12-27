mydict={"name":"Bibhu","age":35,"sex":"male","location":"Bangalore"}

print("\n===========Items()============\n")
##Return dynamic view containing key-pair value tuple
print(mydict.items())

print("\n\n")
print("=====Iterating using Items()==========\n")
for key,value in mydict.items():
    print(key,"=",value)
print("\n\n")

print("\n============UPDATES()==============\n")
##Using updates we can update existing dictonary or add new key pair value
mydict.update({"salary":2000,"name":"Jayant"})
print(mydict)

mydict.update(salary=30000)
print(mydict)

print("\n\n")
print("==========setdefault()============")
##Return the value if key is exist,or else add the key in existing dictonary and return value
result=mydict.setdefault("fatherName","Akhileshwar Pandey")
print(result)##if father is not available then it will add key and return "Akhileshwar Pandey"
print(mydict)
result2=mydict.setdefault("name","Dakshit")##Here it will return "Dakshit" if key "name" already exist
print(result2)

print("\n\n")