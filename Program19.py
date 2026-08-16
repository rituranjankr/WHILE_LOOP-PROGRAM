#Smallest Digit find
n=int(input("Enter the Number :"))
smallest_n = 0
while n!=0:
    digit = n % 10
    if digit > smallest_n:
        smallest_n = digit
    n = n// 10
print(digit)