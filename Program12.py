# Factor of input Number 
n = int(input("Enter the Number :"))
i = 1
while i <= n:
    if n % i == 0:
        print(i)
    i+=1