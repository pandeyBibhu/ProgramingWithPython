print("Seprate even and odd into two sets")
numbers={1,2,3,4,5,6,7,8,9,10}
even={x for x in numbers if x%2==0}
odd={x for x in numbers if x%2!=0}
print(even)
print(odd)

print("\n====Using If else in set comprension\n")

result={"Even" if x%2==0 else "odd" for x in numbers}
print(result)

