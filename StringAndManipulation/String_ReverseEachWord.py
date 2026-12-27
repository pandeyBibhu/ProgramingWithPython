mystr="Bibhu kumar pandey"
newString=mystr.split(" ")
# print(newString[0])
# print(newString[1])
# print(newString[2])
for word in newString:
    print(word[::-1],end=" ")