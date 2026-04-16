# Calculators


def add(x, y):
    return x+y


def sub(x, y):
    return x-y


def mul(x, y):
    return x*y


def div(x, y):
    return x/y


print('''  

 Please Select the Operation !! 
 1. Add 
 2. Substraction
 3. Multiplication
 4. Divide 
                                        ''')

_operation_ = int(input("Select the Operation(1-4)"))

x = int(input(" Enter the no 1."))
y = int(input("Enter the no .2 "))

if _operation_ == 1:
    print(f"{x} + {y}  = {add(x,y)}")
elif _operation_ == 2:
    print(f"{x} - {y}  = {sub(x,y)}")
elif _operation_ == 3:
    print(f"{x} x {y}  = {mul(x,y)}")
elif _operation_ == 4:
    print(f"{x} / {y}  = {div(x,y)}")
else:
    print("Please Enter A Valid Input !!")


