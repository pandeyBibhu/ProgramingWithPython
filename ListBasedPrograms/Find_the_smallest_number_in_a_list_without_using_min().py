def find_Smallest():
    number=[40,60,1,30,5,3]
    smallest = number[0]
    for i in number:
        if smallest>i:
            smallest=i;
    print("Smallest::",smallest)

find_Smallest()