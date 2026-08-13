# 1.
# Program for diff conditions
# a=int(input("Enter 1st no:"))
# b=int(input("Enter 2nd no:"))
# c=int(input("Enter 3rd no:"))
# if a==b==c:
#     print("Equal")
# elif a==b!=c:
#     print("Two equal")
# else:
#     print("All diff")

# 2. [already done above]

# 3.
# Positive no. even/odd
# a=int(input("Enter the number: "))
# if a>=0:
#     print("positive")

#     if(a%2==0):
#         print("even")
#     else:
#         print("odd")

# else:
#     print("Not specify")

# 4.
# Program 
# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))

# if a>b:
#     print(a, "is greater.")
# elif b>a:
#     print(b, "is greater.")
# else:
#     print("Both numbers are equal.")

#     if a>0:
#         print("The number is positive.")
#     elif a<0:
#         print("The number is negative.")
#     else:
#         print("The number is zero.")

# 5.
# Program multiple or not of 3 and 5 
# a=int(input("Enter a number: "))
# if a%3==0 and a%5==0:
#     print("Fizz Buzz")
# elif a%3==0:
#     print("Fizz")
# elif a%5==0:
#     print("Buzz")
# else:
#     print("Nothing")

# 6.
# Program for snapple facts
# import random
# facts={
#     0:"Flammingos turn pink from eating shrimp",
#     1:"The only food that doesnt spoil is honey",
#     2:"Shrimp can only swim backwards",
#     3:"A taste buds life span is about 10 days",
#     4:"It is impossible to sneeze while sleeping",
#     5:"It is illegal to sing off in north canada"
#     }
# print(facts[random.randint(0,5)])

# 7.
# Program for total amount and member or not
# total=float(input("Enter amount: "))
# member=input("Are you a member: (Yes/No): ").lower()

# if total>1000 and member=="yes":
#     discount=total*0.20
# else:
#     discount=total*0.10

# final=total-discount
# print("Final amt: ",final)

# 8.
# Program for weight conversion
# weight=float(input("Enter weight: "))
# planet=int(input("Enter planet no: "))

# if planet==1:
#     print(weight*0.38, "in Mercury")
# elif planet==2:
#     print(weight*0.91, "in Venus")
# elif planet==3:
#     print(weight*0.38, "in Mars")
# elif planet==4:
#     print(weight*2.53, "in Jupiter")
# elif planet==5:
#     print(weight*1.07, "in Saturn")
# elif planet==6:
#     print(weight*0.89, "in Uranus")
# elif planet==7:
#     print(weight*1.14, "in Neptune")
# else:
#     print("Invalid planet")

# 9.
# Program for total mark and percentage
# m1=int(input("Enter mark 1: "))
# m2=int(input("Enter mark 2: "))
# m3=int(input("Enter mark 3: "))
# m4=int(input("Enter mark 4: "))
# total=m1+m2+m3+m4
# percentage=total/4
# print("Total =",total)
# print("Percentage =",percentage)

# if percentage>70:
#     print("Distinction")
# elif percentage>60:
#     print("First Class")
# elif percentage>40:
#     print("Pass")
# else:
#     print("Fail")

# 10.
# Program for bike cost and tax
# cost=int(input("Enter bike cost: "))
# if cost>100000:
#     tax=cost*0.15
# elif cost>50000:
#     tax=cost*0.10
# else:
#     tax=cost*0.05
# print("Total tax =",tax)

# 11.
# Program for company bonus 
# years=int(input("Enter years of service: "))
# if years>10:
#     print("Bonus = 10%")
# elif years>=6 and years<=10:
#     print("Bonus = 8%")
# else:
#     print("Bonus = 5%")

# 12.
# Program for age and wages
# age=int(input("Enter age: "))
# gender=input("Enter gender (M/F): ").lower()
# days=int(input("Enter number of days: "))

# if age>=18 and age<30:
#     if gender=="m":
#         wage=700
#     else:
#         wage=750
# elif age>=30 and age<=40:
#     if gender=="m":
#         wage=800
#     else:
#         wage=850
# total=wage*days
# print("Total wage =", total)

# 13.
# Program making ATM
# balance=5000
# pin=int(input("Enter PIN: "))

# if pin==123:
#     print("1. Withdraw")
#     print("2. Check Balance")
#     print("3. Exit")

#     option=int(input("Enter option: "))

#     if option==1:
#         amt=int(input("Enter amount: "))
#         if amt<=balance:
#             balance=balance-amt
#             print("New Balance =",balance)
#         else:
#             print("Not enough money")
#     elif option==2:
#         print("Balance =",balance)
#     elif option==3:
#         print("Thank you for visiting")
#     else:
#         print("Invalid option")
# else:
#     print("Wrong PIN")

# 14.
# Program small game
# print("Welcome to the Magic Forest")
# way=input("Go north or south? ")

# if way=="south":
#     print("Game Over")
# else:
#     river=input("Cross the river or follow the path? ")

#     if river=="cross the river":
#         print("Game Over")
#     else:
#         creature=input("Choose fairy, ogre or elf: ")

#         if creature=="elf":
#             print("You Win")
#         else:
#             print("Game Over")

# 15.
# Program lift
# a=int(input("Enter current floor: "))
# b=int(input("Enter press floor: "))

# if b>a:
#     print("Up")
# elif b<a:
#     print("Down")
# else:
#     print("Stay")


#pdf ma xa