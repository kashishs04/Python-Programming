a=int(input("ENTER THE FIRST NUMBER: "))
b=int(input("ENTER THE SECOND NUMBER: "))
c=int(input("ENTER THE THIRD NUMBER: "))
d=a/b
if a>b:
    print("a/b: ", d)
    if c==0:
        print("d cannot be divided by c as c=0. Division by zero is not allowed.")
    else:
        print("d/c: ", d/c)
