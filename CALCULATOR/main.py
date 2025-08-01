## Taking inputs from the user to calculate
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

'''
+ => addition
- => subtraction
* => multiplication
/ => division

'''
## Choosing a valid operation
yourstr = input("Choose any operation(+,-,*,/): ")

## performing the calcultion

if(yourstr=='+'):
    add = n1+n2
    print(f"addition of the two numbers = {add}")

elif(yourstr=='-'):
    subtraction = n1-n2
    print(f"subtraction of the two numbers = {subtraction}")

elif(yourstr=='*'):
    multiplication = n1*n2
    print(f"multiplication of the two numbers = {multiplication}")


else:
    try:
        division = n1/n2
        print(f"division of the two numbers = {division}")
    except ZeroDivisionError as ex:
        print(f"Invalid Denominator! , Choose denominator except zero {n2}")