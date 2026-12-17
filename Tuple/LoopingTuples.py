print("=======Looping tuples using for loop======")
t1=(10,20,30,40,50,60,70)
print(t1,end="\n")
for value in t1:
    print(value,end=" ")

print("\n======using range and length=====\n")
for value in range(len(t1)):
    print(t1[value],end=" ")

print("\n====using enumerate()======\n")
for index,value in enumerate(t1):
    print(index,"=",value,end=" , ")

print("\n=====Using while Loop=========\n")
i=0;
while(i<len(t1)):
    print(t1[i],end=" ")
    i+=1
print("\n=====Nested tuples======\n")
t2=((11,22,33),("BR","KA","TN"),(True,False,True))
print(t2)
print(t2[1])
print(t2[1][1])

print("\n=====Tuple comprehension======\n")
t3=(20,30,10,40)
result=tuple(value for value in t3 if value%3!=0)
print(result)
