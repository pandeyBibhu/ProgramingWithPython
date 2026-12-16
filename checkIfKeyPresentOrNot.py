from ListIteration import index

mystr="Bibhu";
print("i" in mystr);
print("j" not in mystr);
for str in mystr:
    if "j" not in str:
        print(str)

mystr2="Bibhu Kumar Pandey";

print(mystr[1])
print(mystr.index("B"))
print(mystr2.count("a"))
print(mystr2.find("b"))
