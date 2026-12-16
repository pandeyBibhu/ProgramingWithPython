mylist=[20,10,30,40,50,60,3,6,9,12,11,15,16,17]
print(len(mylist))
print(mylist.__len__())
divisible=[x for x in mylist if x%3==0]
print(divisible)
notdivisible=[x for x in mylist if x%3!=0]
print(notdivisible)