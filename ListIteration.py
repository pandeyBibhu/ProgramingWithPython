from itertools import count

list1=[20,10,5,30,25,40,15]
print("======for loop=======")
for i in list1:
    print(i)

print("====Using index in for loop=====")
for i in range(len(list1)):
    print("index=",i,"value=",list1[i]);

print("=====Using While loop====")
i=0;
while i< len(list1):
    print("index=",i,"value=",list1[i]);
    i+=1;

print("======Using enumrate=======")
for index,value in enumerate(list1):
    print(index,value);

for index,value in enumerate(list1):
    if value==30:
        print("Element found at ",index," index")
for index,value in enumerate(list1,start=1):
    print(f"{index}.{value}")

print("******Find the duplicate number using enumarate*******")
list2=[40,10,3,5,40,10]
for index,value in enumerate(list2):
    if list2.count(value)>1:
        print("Found at position::",index,"=",value)

print("------Iterate through a String---------")
str="BIBHU"
for index,character in enumerate(str):
    print(index,"=",character)
