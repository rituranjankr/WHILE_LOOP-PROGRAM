#sum of total Odd number between 1 to 20
total = 0 
i =1
while i<=20:
    if i % 2 != 0:
        total +=i
    i +=1
print("Sum of Total odd number between 1 to 20 is ",total)