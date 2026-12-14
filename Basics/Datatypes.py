age=int(input("ENTER AGE: "))
print("age: ", age)
print("type of age: ", type(age))   

price = 99.5
print("price: ", price)
print("type of price: ", type(price))

name = "Python"
print("name: ", name)
print("type of name: ", type(name))

is_student = True
print("is_student: ", is_student)
print("type of is_student: ", type(is_student))

numbers=[1, 2, 3, 4, 5]
print("numbers: ", numbers)
print("type of numbers: ", type(numbers))

number=(1, 2, 3, 4, 5)
print("number: ", number)
print("type of number: ", type(number))

values={1, 2, 3, 4, 5}
print("values: ", values)
print("type of values: ", type(values))

student={"name": "John", "age": 20, "is_student": True}
print("student: ", student)
print("type of student: ", type(student))   

#Explicit type conversion
num=int(input("ENTER NUM: "))
print("type of num: ", type(num))
num=float(num)
print("type of num after explicit conversion: ", type(num))

#Implicit type conversion
a=7
b=6.9
c=a+b
print(f"{a} + {b} = {c}", "type of c: ", type(c))