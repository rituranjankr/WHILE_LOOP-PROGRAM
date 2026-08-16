#sum of number between input numbers 
i = int(input("Enter the Starting Number :"))
n = int(input("Enter the Ending Number  :"))
total = 0 
while i <= n:
    total +=i
    i+=1
print("Total Number of Sum between given number is ",total)