numbers=[10,30,60,80,10,20,30,50]
for index,value in enumerate(numbers):
    if value in numbers[:index]:
        print(numbers[index])