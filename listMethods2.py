list1=[10,5,20,30,40,50,60,30,20,40,20]
list2=["Bibhu","Richa","Jayant","Niti","Akhileshwar","Sandhya"]

print("======Searching and Counting=======")
print(list1.index(30))
print(list2.index("Akhileshwar"))

print(list1.count(20));

print("======in=======")
#check weather item exists
print("Sandhya" in list2)
print(50 in list1)
print(100 in list1)

print("\n=========not in=========\n")
print(30 not in list2)
print("Bibhu" not in list2)

print("\n========Sorting and Reversing=======\n")
unsortList=[50,20,10,5,1,40,2,60]
print("==sort()===")
unsortList.sort()#it will sort the elements in ascending order
print(unsortList)
print("\n=====sort(reverse=true)======\n")
unsortList.sort(reverse=True);#It will sort into descending order
print(unsortList)

print("========Reverse()========")
##Reverse the existing order

unsortList.reverse()
print(unsortList)

print("=====sorted(a)=======")
#This return the new sorted list
newlist=sorted(unsortList)
print(type(sorted(unsortList)))

print("========min========")
#this return the minimum from the list
print(min(unsortList))

print("==========Max===========")
print(max(unsortList))

print("======Sum======")
print(sum(unsortList))