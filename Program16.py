#digit count in Number
n = int(input("Enter a number :"))
result = 0
while n !=0:
    digit = n % 10
    result =result + 1
    n = n//10
print("Total Digit :",result)