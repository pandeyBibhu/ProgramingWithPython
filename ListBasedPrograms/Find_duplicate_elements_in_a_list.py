def duplicateItemInListAndAppendIntoNewList():
    numbers=[10,20,30,10,20,50,60,70]
    newList=[];
    for i in range(len(numbers)):
        if numbers.count(numbers[i])==1:
            newList.append(numbers[i]);
        else:
            print(numbers[i])
    print(newList)

duplicateItemInListAndAppendIntoNewList();




