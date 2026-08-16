# biggest digit find
n = int(input("Enter the Number :"))
largest_n = 0
while n!=0:
    digit = n % 10 
    if digit > largest_n:
        largest_n = digit
    n = n//10
print(digit)
