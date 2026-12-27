from Separate_vowels_and_consonants_from_a_string import consonant

print("======Reverse String using slicing========")
mystr="python"
reverseStr=mystr[::-1]
print(reverseStr)

print("\n=========Reverse String without slicing=======\n")
rev=""
for char in mystr:
    rev=char+rev;
print(rev)

print("\n========plaindrome=======\n")
mystr3="Bibhu"
result="palindrome" if mystr3==mystr3[::-1] else "not palindrome"
print(result)

print("\n======Palindrome without slicing and Using Two pointer apporoach=======\n")
mystr4="AMAAMA"
left=0;
right=len(mystr4)-1;
isPlaindrome=True;
while left<right:
    if mystr4[left]!=mystr4[right]:
        isPlaindrome=False;
        break;
    left+=1
    right-=1;
if isPlaindrome:
    print("Its palindrome")
else:
    print("not palindrome")

print("\n============Seprate Vowel and Consonant==========\n")
text="playwright automation"
vowel1=[]
consonant1=[]
for char in text:
     if char.isalpha():
         if char in "aeiou":
             if char not in vowel1:
                vowel1.append(char)
         elif char not in consonant1:
             consonant1.append(char)
print("vowel::",vowel1)
print("consonant::",consonant1)



