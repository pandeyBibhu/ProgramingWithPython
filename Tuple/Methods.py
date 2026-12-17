from itertools import count
print("=====COUNT()=======")
mytuple=(10,30,20,40,25,60,50,30,40,25);
print(mytuple.count(30));
print(mytuple.count(40))
print(mytuple.count(70))

print("=====\n count the duplicate======\n")
print(mytuple.count(30))
print(mytuple.count(50))
print(mytuple.count(25))
print(mytuple.count(40))

print("\n=====Frequency of each element=======\n")
for i in range(len(mytuple)):
    if mytuple[i] not in mytuple[:i]:
        print(mytuple[i],"=",mytuple.count(mytuple[i]))
print("\n====Frequescy of each element using set========\n")
for i in set(mytuple):
    print(i,"=",mytuple.count(i));


print("\n-------Index()----------------\n")
#index method return the positin of first occurance of specified element
print(mytuple.index(25))