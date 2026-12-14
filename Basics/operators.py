a=6
b=5
c=9

#Comparison operators
print(a>b)
print(a<b)
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)

#Logical operators
print(a>b & a>c)
print(a>b | a>c)
print(not a>b)

#Arithmetic operators
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a//b)
print(a**c)
print(a**(1/2)) #square root of a
print(a**(1/3)) #cube root of a
print(a**(1/4)) #fourth root of a
a=3
print("new a:", a)

#Assignment operators
a+=3
print("new a:", a)
a-=2
print("new a:", a)
a*=4
print("new a:", a)
a/=2
print("new a:", a)
a%=3
print("new a:", a)

#Bitwise operators
a=6
b=5
print("a in binary:", bin(a))  #Printing a in binary
print("b in binary:", bin(b))  #Printing b in binary
print("a&b:", a&b)  #And operator
print("a|b:", a|b)  #Or operator
print("a^b:", a^b)  #Xor operator
print("a<<1:", a<<1) #Left shift operator
print("a>>1:", a>>1) #Right shift operator  
print("~a:", ~a)     #Not operator

#Unary operators
a=5
print("a:", a)
a-=a
print("a:", a)
a+=a
print("a:", a)
a*=a
print("a:", a)
a**=a
print("a:", a)

#Ternary operator
num = 6
x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"
print(x)

#Identity operators
a=5
b=5
print(a is b)
print(a is not b)

#Membership operators
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)

