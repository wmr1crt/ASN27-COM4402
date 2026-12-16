'''while True:
    input1 = input("pick first number?")
    try:
        num1 = int(input1)
    except ValueError:
        print("please enter a valid number")
        continue
    break
while True:
    input2 = input("pick a second number?")
    try:
        num2 = int(input2)
    except ValueError:
        print("please enter a valid number")
        continue
    break
'''

def validInt(prompt):
    num = input(prompt)
    while True:
        try:
            num = int(num)
        except ValueError:
            print("please enter a valid number")
            continue
        break
    return num

#MAIN PROGRAM
number1=validInt("Enter first number:?")
number2=validInt("Enter second number:?")
total = number1 + number2
print ("the two numbers added equals", total)
