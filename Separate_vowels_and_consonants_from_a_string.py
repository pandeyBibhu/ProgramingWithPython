mystr="bibhu pandey"
vowel=[]
consonant=[]
for index,value in enumerate(mystr):
    if value in "aeiou":
        vowel.append(mystr[index])
    elif value.isalpha():
        consonant.append(value)

print(vowel)
print(consonant)