def checkAnagramWithoutSorted():
    mystr = "debit card"
    mystr2 = "bad credit"
    # Whiel using isAlpha it will ignore spaces completely and add only alphabets into list
    # s1 = [ch.lower() for ch in mystr if ch.isalpha()]
    # s2 = [ch.lower() for ch in mystr2 if ch.isalpha()]
    s1 = list(mystr.lower())
    s2 = list(mystr2.lower())
    isAnagram = len(s1) == len(s2)
    if isAnagram:
        for char in s1:
            if char in s2:
                s2.remove(char)
            else:
                isAnagram = False
                break
    print("It's an anagram string" if isAnagram else "Not an anagram string")

def checkAnagramWithSorted():
    mystr1="silent"
    mystr2="listen"
    s1=sorted(char.lower() for char in mystr1 if char.isalpha())
    s2=sorted(char.lower() for char in mystr2 if char.isalpha())
    if s1==s2:
        print("its an anagram")
    else:
        print("its not anagram")
from collections import Counter;
def checkAnagramWithCounter():
    mystr1="earth"
    mystr2="hater"
    c1=Counter(char.lower() for char in mystr1 if char.isalpha())
    c2=Counter(char.lower() for char in mystr2 if char.isalpha())
    if c1==c2:
        print("Its Anagram String")
    else:
        print("Its not Anagram String")


checkAnagramWithoutSorted()
checkAnagramWithSorted()
checkAnagramWithCounter()