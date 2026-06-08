# in this code the user inputs two numbers
# the program compares the numbers based on the observation
# performs different or similar operations

a = int(input("Enter a number for a: "))
b = int(input("Enter a number for b: "))

if a > b:
    print(f"{a} - {b} = {a-b}")
elif b > a:
    print(f"{b} - {a} = {b-a}")
else:
    print(f"{a} and {b} are the same")
    
# that was intense fr 
# so many small bugs but i leanrt i have to actually declare
# the type of variable i was receiving 