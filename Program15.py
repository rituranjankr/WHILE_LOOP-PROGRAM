#Plindrome Number Check 
n = int(input("Enter the Number :"))
result = 0
temp = n 
while n!= 0:
    digit = n % 10 
    result = result * 10 + digit
    n = n//10
if temp == result:
    print("This Number is Plindrome !")
else:
    print("This is not Plindrome !")
