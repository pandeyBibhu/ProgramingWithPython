mylist=[10,20,30,-10,-20,-30,0,-1,2,1.5,3]
positive=[item for item in mylist if item>=0]
negative=[item for item in mylist if item<0]
print(positive)
print(negative)