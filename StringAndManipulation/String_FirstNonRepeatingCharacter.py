from collections import Counter;
def chekFirstNonRepeatingCharacterWithCounter():
     mystr1="Automation"
     counts=Counter(mystr1.lower())
     # print(counts)
     for char in mystr1:
         if counts[char]==1:
             print(char)
             break
def chekFirstNonRepeatingCharacterWithFindAndRfind():
    mystr1="Automation"
    for char in mystr1.lower():
        if mystr1.lower().find(char)==mystr1.lower().rfind(char):
            print(char);
            break;
chekFirstNonRepeatingCharacterWithFindAndRfind()
chekFirstNonRepeatingCharacterWithCounter()
