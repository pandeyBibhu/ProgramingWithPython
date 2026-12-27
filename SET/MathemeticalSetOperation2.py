####Set relationship methods
print("\n======issubset()=========\n")
# Checks whether all elements of the first Set are present in the second Set.
s1={10,20}
s2={10,20,30,40}
print(s1.issubset(s2))#true
print(s2.issubset(s1))#false

print("----using <= operator-----")
print(s1<=s2)
print(s2<=s1)

print("\n=======IssuperSet()==========\n")
# Checks whether the first Set contains all elements of the second Set.
print(s1.issuperset(s2))#Flase
print(s2.issuperset(s1))#True
print("\n------Issuperset(>=) operator-------\n")
print(s1>=s2)#false
print(s2>=s1)#True

print("\n=======IsDisjoint()=========\n")
# Checks whether two Sets have no common elements.
print(s1.isdisjoint(s2))#False
print(s2.isdisjoint(s1))#False

# 12. All operators supported by Set
# Operator	Purpose	Example
# \|	Union	A \| B
# &	Intersection	A & B
# -	Difference	A - B
# ^	Symmetric difference	A ^ B
# ==	Equal Sets	A == B
# !=	Unequal Sets	A != B
# <=	Subset	A <= B
# <	Proper subset	A < B
# >=	Superset	A >= B
# >	Proper superset	A > B
# in	Membership	10 in A
# not in	Non-membership	10 not in A
# \|=	Union update	A \|= B
# &=	Intersection update	A &= B
# -=	Difference update	A -= B
# ^=	Symmetric difference update	A ^= B
