a=input("enter first number : ")
b=input("enter second number : ")
print("enter the operator ")
operator=input()
if operator=='+':
    print("Addition =",float(a)+float(b))
elif operator=='-':
    print("Subtraction =",float(a)-float(b))
elif operator=='*':
    print("Multiplication =",float(a)*float(b))
elif operator=='/':
    print("Division =",float(a)/float(b))
elif operator=='%':
    print("Modulus =",float(a)%float(b))
elif operator=='**':
    print("Exponentiation =",float(a)**float(b))
elif operator=='//':
    print("Floor Division =",float(a)//float(b))
    
