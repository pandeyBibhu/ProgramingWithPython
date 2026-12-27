from collections import Counter;
mystr="Automation"
result=Counter(mystr)
print(result)
for key,value in enumerate(dict(result)):
    print(value," ",result[value])
print("\n============\n")
for key,value in result.items():
    print(key," ",value)