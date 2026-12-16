list1=[1,2,3,4,5,6,7,8,9]
print("====Access items based on indexes====")
print(list1[0])
print(list1[1:4])
print(list1[-1])
print(list1[3:])
list1[3]="Bibhu";
list1[4]=list1.append("Jayant")#append return none hence at 4th index none will be addedd.
print(list1)
#If you want to insert at particular index or want to modify
list1.insert(5,"Chandan");
print(list1)
del list1[5]
print(list1)
print("Size of the list::",list1.__len__())

print("====Searching and element in list====")
if 4 in list1:
    print("Yes available")
else:
    print("Not present")
print(6 in list1)

print("====check the absence====")
print(list1)
print("Richa" not in list1)
print("Bibhu" not in list1)

print("====concatenation of lists====")
mylist1=[1,2,3]
mylist2=[4,5,6]
print(mylist1+mylist2)
print([1,2]+[3,5])

print("=====Repetations========")
mylist3=[1,2]*3
print(mylist3)
print([2,3]*2)

print("=======delete the element=======")
mylist4=[2,3,4,5,6]
del mylist4[3]
print(mylist4)

print("====Slicing the List items=====")
print(list1);
print("First three elements::",list1[:3])
print("Last three Elements::",list1[-3:])
print("Elements from 2nd index::",list1[2:])
print("Elements from 2 to 5th Index::",list1[2:5])
print("Every second element::",list1[::2])
print("Every third element::",list1[::3])

print("-----Reverse the list--------")
list2=[10,20,30,40,50,60]
print(list2[::-1])

print("\n====copy the list========\n")
list3=list2[:];
print(list3)
