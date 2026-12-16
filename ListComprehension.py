list1=[1,2,3,4,5,6,7,8,9]

print("===Square each number using for loop=====")
newList=[]
for i in list1:
    newList.append(i*i)

print(newList)

print("\n=======Using comprehension======\n")
square= [x*x for x in list1]
print(square)

even=[x for x in list1 if x%2==0]
print(even)
odd=[x for x in list1 if x%2!=0]
print(odd)

a = [10, 20, 30, 40, 50]

print(sum(a))       # 150
print(min(a))       # 10
print(max(a))       # 50
print(len(a))       # 5
print(any(a))       # True
print(all(a))       # True