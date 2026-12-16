# Slicing in Python extracts a subset of elements from sequences like lists, strings, and tuples using the syntax sequence[start:stop:step].
# It returns a new sequence without modifying the original.
#
# Core Syntax & Parameters
#
# • start (Inclusive). The index where the slice begins.
# Defaults to 0 (or the end of the sequence if step is negative).
# • stop (Exclusive). The index where the slice ends—the item at this index is not included.
# Defaults to the end of the sequence.
# • step (Optional). The interval between each item. Defaults to 1.
# Use a negative number to move backward

myName="Bibhu Kumar Pandey";
print(myName)
print(myName[1:5])
print(myName[1:])
print(myName[3:]+myName[:3])
print(myName[-5:-1])
print("\n===========Slicing List==========\n")
mylist=[10,20,30,40,50,60,70,80]
print(mylist[1])
print(mylist[:1])
print(mylist[1:])

print(mylist[::5])
print(mylist[1:5])
print(mylist[:7:2])
print(mylist[:8])
print(mylist[7::-1])