
'''
for i in range(1,6):
 print (i)
'''
'''
for i in range(2,8,2):
    print(i)
'''
'''
name = "mithra"
age = 21
print("name:",name)
print("age:",age)
'''
'''
i = 2
while i<=5:
    print(i)
    i += 1
'''
'''
name = "mithra"
print(name[0])
print(name[0:3])
print(name.upper)
print(name.lower)
'''
#practice
#add
'''
a = 12
b = 12
print(a+b)
'''

#swap
'''
a = 10b = 20
a,b = b,a
print("a:",a)
print("b:",b)
'''
#even or odd
'''
a = 2
if a%2 ==0:
    print("even")
else:
    print("odd")
    '''
#positive or negative
'''
num = -5
if num >=0:
        print("positive")
else:
        print("negative")
'''
#largest of two num
'''
a = int(input("enter a num:"))
b = int(input("enter a num:"))   
largest = a if a > b  else b
  '''
# leap year
'''
year = int(input("enter a year:"))
if year%100 == 0:
    print("not a year:")
elif year%4==0:
    print("leap year:")
elif year%400 == 0:
    print("leap year:")
else:
    print("not a leap year:")
'''
'''
for i in range(1,6):
 for j in range(i):
    print("*",end = "")
print()
'''
'''
#print numbers 1 to 100
for i in range(1,101):
    print(i)
'''
'''
n = int(input("enter a number:"))

for i in range(1,11):
    print(n, "x",i, "=",n*i)

'''
'''
n = int(input("enter a number:"))
for i in range(1,11):
     print(n,"x",i, "=",n*i)
'''
#sum of first n natural numbers
'''
n = int(input("enter a num:"))
total = 0

for i in range(1,n+1):
        total = total + i
print("Sum:",total)
'''
#factorial
'''
n = int(input("enter a number:"))
fact = 1
for i in range(1,n+1):
        fact =  fact*i
print("factorial:",fact)
'''
#prime not a prime num
'''
n = int(input("enter a number:"))
if n<=1:
        print("not a prime num")
else:
    for i in range(2,n):
        if n %i==0:
            print("not a prime num")
            break
    else:
        print("prime number")
'''
#print fabinocci series
'''
n = int(input("enter a number:"))
a = 0
b = 1
for i in range(n):
          print(a,end=" ")
          a,b = b,a+b
'''
#reverse a number
''''
n = int(input("enter a number:"))
reverse = 0
while n > 0:
    digit = n%10
    reverse = reverse *10+digit
    n = n // 10
print("reversed num:",reverse)
'''
#reverse a string
'''
s = input("enter a string:")
reverse = s[::-1]
print("reversed string:",reverse)
'''
#even or odd
'''
num = int(input("enter a number:"))
if num%2 == 0:
    print("even")
else:
    print("odd")
'''
#prime or not prime
'''
num = int(input("enter a num:"))
if num<=1:
 print("not prime")
else:
    for i in range(2,num):
     if num%i==0:
        print("not prime")
        break
     else:
         print("prime number")
'''
#factorial
'''
n = int(input("enter a number:"))
fact = 1
for i in range(1,n+1):
    fact = fact*i
print("factorial:",fact)
'''
#fabinocci series
'''
n = int(input("enter a num:"))
a = 0
b = 1
for i in range(n):
    print(a,end="")
    a,b = b,a+b
'''
#palindrome
'''
n = int(input("enter a number:"))
original = n
reverse = 0
while n>0:
    digit = n%10
    reverse = reverse*10+digit
    n = n//10
if original == reverse:
    print("palindrome")
else:
    print("not a palindrome")
'''
#reverse a number
'''
n = int(input("enter a number:"))
reverse = 0
while n>0:
            digit = n%10
            reverse = reverse*10+digit
            n = n//10
'''
#amstrong number
n = int(input("enter a number:"))
original = n
total = 0
power = len(str(n))
while n>0:
        digit = n%10
        total = total+digit**power
        n= n//10
if total == original:
    print("amstromg num")
else:
    print("not an amstrong num")

