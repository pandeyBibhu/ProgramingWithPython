list1=[10,20,15]
largest=list1[0];
secondLargest=0;
for currentNumber in list1:
    if largest < currentNumber :
        secondLargest=largest;
        largest=currentNumber;
    elif currentNumber>secondLargest and currentNumber!=largest:
        secondLargest=currentNumber;


print("Largest::",largest)
print("Second Largest::",secondLargest)

print("Using sorting")
numbers=[40,5,20,1,50]
sorted(numbers)
print(numbers)
