def add(a,b):
    return a+b;
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b;
def division(a,b):
    return a/b;
number_1=int(input("enter the first number:"))
number_2=int(input("enter the second number:"))
select=input("select operation;+,-,*,/:")
if select =="+":
    print(number_1,"+",number_2,"=",add(number_1,number_2))
elif select =="-":
    print(number_1,"-", number_2,"=",subtract(number_1,number_2) )
elif select =="*":
    print(number_1,"*",number_2,"=",multiply(number_1,number_2))
elif select == "/":
    print(number_1,"/",number_2,"=",division(number_1,number_2))
else:
    print("invalid operation:")      

    