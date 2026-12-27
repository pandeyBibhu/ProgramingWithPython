mystr="automation"
newstr={}
unique=""
for char in mystr:
     newstr[char]=newstr.get(char,0)+1
for key,value in newstr.items():
    if value>1:
        print(key,"=",value)
    else:
         unique=unique+key
print(unique)

