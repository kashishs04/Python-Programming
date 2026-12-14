#Program to find the grade of a student based on marks obtained.
marks=int(input("ENTER THE MARKS: "))
if marks>=90:
    print("GRADE A")
elif marks>=80:
    print("GRADE B")
elif marks>=70: 
    print("GRADE C")
elif marks>=60:
    print("GRADE D")
elif marks>=50:
    print("GRADE E")
else:   
    print("GRADE PASS")