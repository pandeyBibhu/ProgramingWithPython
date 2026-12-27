mystr="automation playwright"
newStr=[]
unique=""
for char in mystr:
    if char not in newStr:
        newStr.append(char)
for char in newStr:
    print(unique+char,end="")

