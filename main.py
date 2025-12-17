try:
    num = int(input("enter a number"))

    print("the no. is ",num)

except ValueError as ex:
    print("exception ", ex)
    