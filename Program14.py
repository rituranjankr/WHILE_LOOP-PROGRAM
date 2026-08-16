#Number Reverse 
n = int(input("Enter the Numebr :"))
rev_n = 0 
while n != 0:
    digit = n % 10 # only remain last degit
    rev_n = rev_n*10 + digit # 
    n =n // 10
print(rev_n)
