num1=float(input("Enter number 1:"))
num2=float(input("Enter number 2:"))
oper=input("Enter the operation") #by default string

if oper=="+":
    print(num1+num2)
elif oper=="-":
    print(num1-num2)
elif oper=="*":
    print(num1*num2)
elif oper=="/":
    if num2!=0:
        print(num1/num2)
    else:
        print("zerodiverror")
else :
    print("invalid")


