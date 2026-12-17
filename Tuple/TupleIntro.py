print("\n====Different ways to create tuples=======\n")
print("\n=====empty tuple\n")
emptyTuple=();
print(emptyTuple)
print(type(emptyTuple))

print("\n======Multiple elements======\n")
myTuple=("Bibhu","Jayant","Akhileshwar","Sandhya","Niti","Sandhya","Dakshit","Nishchay","Sreedha")
print(myTuple)
print(myTuple[2])

print("\n===Single element=====\n")
singleTuple=(10,);
singleTuple2=(30,)
print(singleTuple," ",type(singleTuple))
print(singleTuple2," ",type(singleTuple2))

print("\n=====tuple without paranthesis=====\n")
withoutParanthesis="Bibhu","kumar",10
print(withoutParanthesis," ",type(withoutParanthesis))

print("\n=====tuple constructor======\n")
mylist=[10,20.30,40]
number=tuple(myTuple)
print(number," ",type(number))

print("\n======Multiple data types=======\n")
tup=("Bibhu",30,"kumar",True);
print(tup," ",type(tup))

print("\n====Accessing the tuple by indexing======\n")
print(myTuple[-1])
print(myTuple[1])