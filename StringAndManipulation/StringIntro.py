##String in pythin is sequence of character which is used to represent as string.
#unlike java,String in python doesnt have char DataType hence in python a single character also considered as String.
##How to create string in Python
#We can create string in python following double quote,single quote and triple quote.
#We can create by using string constructor also.
mystr="playwright"
print(mystr)
mystr2='python'
print(mystr2)

mystr3=str("Bibhu Pandey")
print(mystr3,type(mystr3))

print("\n====Escape charactersss=============\n")
print("new line::","\n")
print("\tHorizontal tab::","\t")
print("Backslash::","\\")
print("Single quite::","\'")
print("Double quote::","\"")
print("carrige return::","\r")
print("backspace::","\b")
print("front feed::","\f")
print("Vertical Tab::","\v")
print("unicode space::","")


print("\n==========raw String============\n")
path = r"F:\PlaywrightFramework_Python\Tests"

print(path)

