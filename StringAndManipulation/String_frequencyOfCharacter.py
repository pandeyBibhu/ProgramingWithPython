from collections import Counter
mystr="automation"
newStr={}
for char in mystr:
    newStr[char]=newStr.get(char,0)+1
for key,value in newStr.items():
    print(key,"=",value)

print("\n======Using counter========\n")

print(Counter(mystr))

