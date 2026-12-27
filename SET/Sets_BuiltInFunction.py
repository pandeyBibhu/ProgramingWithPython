print("=======len()=======")
s1={1,2,3,4,5,6,7,8,9}
print("Length of set is::",len(s1))
print("Minimum in Set::",min(s1))
print("maximum od set::",max(s1))
print("Sum of set elements::",sum(s1))
print("Sorted set::",set(sorted(s1)))#sorted always return in list
s2={True,False,True}
print(any(s2))
print(all(s2))
print(list(s1))
print(tuple(s1))
s3=frozenset(s1)
print(s3,type(s3))

print("\n========Set comprehension=========\n")
s4={20,10,30,15,40,35,33,23}
result={x for x in s4 if x%5!=0}
print(result)

print("\n=====Print sets of squares======\n")
myset=set();
for x in range(1,7):
    myset.add(x*x);
print(set(sorted(myset)))
