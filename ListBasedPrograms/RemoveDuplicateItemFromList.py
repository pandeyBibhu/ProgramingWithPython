def removeDuplicatedFromList():
    numbers=[20,10,30,10,20,50,60,70]
    i=0;
    while i <len(numbers):
        if numbers.count(numbers[i])>1:
            numbers.pop(i)
        else:
            i+=1;
    print(numbers)

removeDuplicatedFromList();