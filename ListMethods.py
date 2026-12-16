numList=[10,20,30,40,50]
strList=["KA","BR","TN","MH","DL"]

print("=====append()=======")
numList.append(80);#Its add the item at the end
print(numList)
strList.append("UP")
print(strList)

print("\n=======Insert()========\n")
#To add the element at the specific index
print(numList)
numList.insert(3,25);
print(numList)
numList.insert(0,5)
print(numList)

print("\n=====extend()==========\n")
#To Add multiple elements
print(strList)
strList.extend(["JH","KO","UK"])
print(strList)

print("=======Removing elements==========")
numlist2=[1,2,3,4,5,6,7,8,9]
numlist2.remove(2)
print(numlist2)

#pop will remove the element based in index and return the number
print(numlist2)
print(numlist2.pop(3))
print(numlist2.pop())#If we dont pass any index value then it will delete last item
print(numlist2)
# numlist2.clear()
# print(numlist2)

del numlist2[2]
print(numlist2)


