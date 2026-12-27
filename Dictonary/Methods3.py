mydict={"name":"Bibhu","age":35,"salary":30000,"location":"Bangalore"}
print(mydict)
print("\n===================POP()===========================\n")
###Remove specified keys and return value
result=mydict.pop("salary")
print(result)
print(mydict)

#mydict.pop("salary")##If key is not exist then keyError will be thrown
#print(mydict)

##to void the error we can pass default value if key not exist
result2=mydict.pop("salary","Key not found")
print(result2)
print(mydict)

print("\n\n")
print("\n=======popitems()============\n")
##Remove and return last inserted key-value pair
#it follows LIFO(last in first out)
result3=mydict.popitem()
print(result3)
print(mydict)

print("\n========CLEAR()==========\n")
mydict.clear()
print(mydict)
