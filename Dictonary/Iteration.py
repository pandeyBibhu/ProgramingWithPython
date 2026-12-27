mydict={"name":"Bibhu","age":35,"salary":30000,"location":"Bangalore"}
print("\n=========Iterating by Keys==============\n")

for key in mydict.keys():
    print(key);

print("\n====Iterating using values============\n")
for value in mydict.values():
    print(value)

print("\n===========Iterating using Items==========\n")

for key,value in mydict.items():
    print(key," ",value)

print("\n=======Iterating using enumerate========\n")
for index,value in enumerate(mydict):
    print(index," ",value," ",mydict[value])

