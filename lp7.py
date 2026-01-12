'''
Docstring for Python.lab program sem 1.lp7

Develop a function named DivExp which takes TWO parameters a, b and returns a value c
(c=a/b). Write a suitable assertion for a>0 in function DivExp and raise an exception for when
b=0. Develop a suitable program which reads two values from the console and calls a function
DivExp.

'''

def DivExp(a,b):
    
    #assertion error:
    assert a>0, "The Numerator must be greater than zero"

    #raising error:
    if b==0:
        raise ValueError("The Denominator can't be zero")

    #performing dvision
    c=a/b
    return c

num1=float(input("Enter the Numerator : "))
num2=float(input("Enter the Denominator : "))

try:
    q=DivExp(num1,num2)
    print(f"The result of division is : {q:.3f}")
    

except ValueError as ve:
    print(ve)

except AssertionError as ae:
    print(ae)

