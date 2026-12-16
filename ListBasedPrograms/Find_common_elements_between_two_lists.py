mylist1=[10,20,30,40,50]
mylist2=[30,20,10,60,70]
common=[];
for i in mylist1:
    for j in mylist2:
        if i==j:
            if i not in common:
              common.append(i)

print(common);