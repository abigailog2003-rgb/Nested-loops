wrd = input("Please enter a word ")
char = input("Please enetr the character you want to find ")
i=0
count = 0

while (i <len(wrd)):
    if (wrd [i]==char):
     count = count+1
    i = i + 1
print("The number of the  time the character occours is ",count)