mydict={"name":"Bibhu","age":35,"salary":30000,"location":"Bangalore"}
print(mydict)
print("\n===============COPY()=================\n")

mydict2=mydict.copy()
print(mydict2)

print("=======fromkeys()========\n")
###Using this we can create new dictonaries using common collection of keys and default values
mydict3=dict.fromkeys(["fruiteName","price","Weight"],None)
print(mydict3)
print("\n\n")