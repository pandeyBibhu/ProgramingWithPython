from shlex import join

mystr="Automation with playwright1212"
print(mystr)
print("\n======spliting()========\n")
print(mystr.split())
print("\n===rsplit()===\n",mystr.split(",",1))
print("\n===rsplit()===\n",mystr.rsplit(",",1),)

message = "Login Successful\nOrder Created\nPayment Completed"
print(message.splitlines())

greeting="welcome to python world"
print("B".join(greeting))

print("\n========Replace()==========\n")
mystr2="Welcome to python world"
print(mystr2.replace("python","java"))
print(mystr2.replace("python","playwright",count=1))
print("bearer 12345".removeprefix("bearer"))

filename="filename.json"
print(filename.removesuffix(".json"))


