#number count between 1 to 100 divisible by 3
n =0
i =1
while i<= 100:
    if i % 3 == 0:
        n += 1
    i += 1
print(n)