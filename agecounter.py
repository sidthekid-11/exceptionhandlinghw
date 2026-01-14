try:
    numbers=int(input("Please enter your age: "))
    print("The age entered by you is",numbers)
except ValueError as ex:
    print("Exception",ex)
if numbers% 2 == 0:
    print("Your age is an even number")
else:
    print("Your age is an odd number")