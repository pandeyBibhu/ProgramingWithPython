mystr="automation testing"
print(mystr)
print("\n====Indexing======\n")
print(mystr[0])
print(mystr[2])
print(mystr[-1])
print(mystr[-2])
# print(mystr[20])#Index out of range

print("\n=========Slicing=========\n")
#Slicing we use to extract the portan of string and perform operation on it or by using that.
#string[start:stop:step]

mystr2="playwright"
print(mystr2[0:10])
print(mystr2[0:10:2])
print(mystr2[::-1])
print(mystr2[::-2])
print(mystr2[::2])

mynumber="12345678909876"
print(mynumber[-4:])
print(mynumber[-7:-4])