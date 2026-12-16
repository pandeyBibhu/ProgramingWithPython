numbers=[10,20,40,20,10,40,50,60,70]
n=0;

for index,value in enumerate(numbers):
    if value not in numbers[:index]:
        print(numbers[index],"=",numbers.count(value))
