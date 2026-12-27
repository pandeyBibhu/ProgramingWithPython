mystr="python"
print(mystr)
print("\n========concatenation==========\n")
mystr2="Ja"+"va"
print(mystr2)
mystr=mystr+mystr2;
print(mystr)

print("\n\n")
print("=========repetation=======")
mystr3="AB";
print(mystr3*2)#ABAB

print("\n\n")
print("=======searching using IN==========")
print("py" in mystr)#true
print("=========Checking if not present using NOT IN==========")
print("py" not in mystr3)#true

print("=========Equal to Operator(==)=========")
print("QA"=="QA")#True
print("QA"=="DEV")#False
print(12=="QA")#false
print("=========Not equal to(!=)=============")
print(10!=10)#flase
print(20!=10)#True
print("Bibhu"!="bibhu")#True

print("==============greater than(>)===============")
print(10>5)#true
print('B'>'A')#True
print(30>40)#False

print("=========less Than(<)==============")
print(10<20)#False
print(20<30)#True
print('A'<'C')#True

print("=======Greater than equal to(>=)==============")
print(10>=10)#True
print(20>=10)#True

print("=======Less tha equal too(<=)==============")
print(10<=20)#True
print(10<=10)#True