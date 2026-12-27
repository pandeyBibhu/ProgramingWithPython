mylist=[50,20,10,60,40,50,70,80,20,90]
visited=set();
duplicate=[];
for x in mylist:
    if x not in visited:
        duplicate.append(x)
        visited.add(x)
print(sorted(duplicate))


