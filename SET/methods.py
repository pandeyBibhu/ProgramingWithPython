s1=set();
print(s1," ",type(s1))
#Adding elements into set

s1.add(20)
s1.add("Bibhu")
print(s1)
s1.add((10,20))#We can add multiple element as tuple
print(s1)

print("======update the set values===========")
s2=set();
s2.add(10)
l1=[10,20,30,40]
s2.update(l1)
print(s2)

print("======Removing the elements from sets=======")
s2.remove(10)
print(s2)

s2.discard(100)
# s2.remove(100)
print(s2)

s2.pop()
print(s2)

s2.clear()
print(len(s2))

s2=s1.copy()
print(s2)

print("\n======Assignment copy=======\n")
s3={10,20,30,40}
s4=s3
s4.add(50)
print(s4)
print(s3)