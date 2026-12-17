myNumbers=[9,1,2,4,3,1,4,5,7,6,8,9]
duplicate=[]
unique=[]
for i in myNumbers:
    counts=myNumbers.count(i)
    if counts>1:
        if i not in duplicate:
            duplicate.append(i)
    else:
        unique.append(i);

print(duplicate)
print(unique)

print("\nWithout using count\n")
visited = set()# it contains only unique elements

duplicate1 = [] #Empty list

for i in myNumbers: #here iterate each items of list
    if i in visited:  #here it check if items are seen so far
        duplicate1.append(i) #if above condition is true Means Items are appearing again,hence Duplicate
    else:
        visited.add(i)  #if item not seen so far then add in the set
unique1=[i for i in myNumbers if i not in duplicate]

print(duplicate1)  # [1, 4, 9]
print(unique1)

print("\nRemoving the duplicate elements and Printing the elements\n")
mylist=[1,2,3,4,5,6,5,4,1];




