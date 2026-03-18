lower=int(input("Pleas enter the number you the lowest number "))
upper = int(input("Please entyer the highest number you want to go to "))

for num in range(lower,upper + 1):
   if num>1:
      for i in range(2,num):
         if (num%i)==0:
            break
      else:
            print("The prime number are",num)