try:
    num1,num2 = eval(input("enter two no.,seperated by comma"))
    result = num1/num2
    print("result is ",result)
except ZeroDivisionError:
    print("divison by zero is an error")

except SyntaxError:
    print("comma is missing")

except :
    print("wrong input")

else:
    print("no exception")

finally:
    print("this will print no matter what!")