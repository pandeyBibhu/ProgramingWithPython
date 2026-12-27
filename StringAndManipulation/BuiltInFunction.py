mystr="Automation"
print(mystr)
print("\n=====length using len()===========\n")
print(len(mystr))

print("===========sconstructor()==========")
print(str("Bibhu"))

print("=============MIN()============")
print(min(str("Bibhu")))

print("=======MAX()=========")
print(max(str("Bibhu")))

print("===========sorted()==========")
print(sorted(str("Bibhu")))

print("===========list()===========")
print(list(str("playwright")))

print("=============tuple()============")
print(tuple(str("playwright")))

print("============set()=========")
print(set(str("automation")))

print("=======enumerate()============")
for x,y in enumerate(str("automation")):
    print(x,' ',y)

print("========reversed iterator()=============")
for x in reversed(str("playwright")):
    print(x,end=" ")