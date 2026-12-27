###Union
#Common and combining element from two sets which is unique
print("\n=========UNION()---------\n")
s1={10,20,30,40}
s2={30,40,50,60}
result=s1.union(s2);
print(result)

print("\n------Union Operator(|)-----------\n")
result1=s1|s2
print(result1)

##Intersection
#Return the element which is common in two sets.
print("\n======Intersection=======\n")
result3=s1.intersection(s2)
print(result3)

print("\n--------&-operator-----\n")
result4=s1&s2;
print(result4)

##Differences
#Return the element available in first set
print("\n========Differences=========\n")
result5=s1.difference(s2);
print(result5)
result6=s2.difference(s1)
print(result6)

print("\n-------Differences (-) operator--------\n")
result7=s1-s2;
result8=s2-s1;
print(result7)
print(result8)

print("\n=======Symetric Differences=========\n")
##Returns elements that are present in either Set but not in both.
result9=s1.symmetric_difference(s2)
print(result9)

print("\n-----Using ^ operator-------\n")
result10=s1^s2;
print(result10)

print("\n========Intersection update========\n")
##Keep only common element in original set
s3={10,20,30,40}
s4={30,40,50,60}
result11=s3.intersection_update(s4);
print(s3)
print(s4)
result12=s4.intersection_update(s3);
print(s3)
print(s4)

print("\n=======Difference-Update========\n")
a={10,20,30,40}
b={30,40,50,60}
a.difference_update(b)
print(a)
print(b)

print("\n======Symmetric difference update=====\n")
# Updates the original Set with non-common elements.
x={10,20,30,40}
y={30,40,50,60}
x.symmetric_difference_update(y)
print(x)
print(y)