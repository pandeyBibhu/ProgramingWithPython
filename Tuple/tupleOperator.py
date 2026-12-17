print("=====concatenation===========")
mytuple=(10,4,2,3,30,20,50)
mytuple2=(90,20,40,50,60)
thirdTuple=mytuple+mytuple2
print(thirdTuple)

print("\n======repetation=====\n")
print(mytuple*2)

print("\n======Membership(in/not in)\n")
print(20 in mytuple)
print(100 not in mytuple2)

print("\n====comparison======\n")
#Tuple compare lexigrapically
t1=(1,2)
t2=(2,4)
print(t1<t2)
t3=(2,4)
print(t2==t3)

print("\n====packing tuple======\n")
t4="Bibhu","Kumar","Pandey"
print(t4)
print("\n====Unpacking======\n")
t5=("Bibhu",30,"Bangalore")
name,age,address=t5
print(name)
print(age)
print(address)

print("\n=====Extened unpacking=====\n")
t6=(10,20,40,30,60)
first,*middle,last=t6
print(first)
print(middle)
print(last)

print("\n====Swapping the varible===\n")
a=10
b=20
print("a=",a," ","b=",b)
a,b=b,a;
print("a=",a," ","b=",b)

print("\n=====Returning multiple values from function=====\n")
def multipleValues():
    return "Bibhu",30,"Bangalore"
name,age,address=multipleValues();
print("Name=",name,"age=",age,"address=",address)