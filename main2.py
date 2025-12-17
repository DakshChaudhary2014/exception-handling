valid = False
while not valid:
    try:
        num = int(input("enter a num"))

        while num%2 == 0:
            print("hello")

        valid = True
    except ValueError:
        print("invalid")
        