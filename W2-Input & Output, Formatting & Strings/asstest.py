quiz = [["capital of UK","A: belfast","B: london","C: manny","D: brum","B"],
 ["what is the colour of london","A: blue","B: red","C: white","D: brown","A"]]
while True:
#look into slicing lists as it currently outputs the answer on the end
    print(quiz[0])
    ans1 = input("A, B, C, D?\n")
    ans1 = ans1.upper()
    if ans1 in ["A","B","C","D"]:
        print("valid response")
        break
    else:
        print(f"{ans1} is invalid, try again")



while True:
    if ans1 == (quiz[0][-1]):
        print("your right")
    else:
        print("your wrong")
#question 1 of the quiz is more finalised 2 nto so much
    print(quiz[1])
    ans2 = input("A, B, C, D?\n")
    ans2 = ans2.upper()
    try:
        ans2 = str("A","B","C")
    except ValueError:
        print("please enter a valid answer")
        continue
    break
if ans2 == (quiz[1][-1]):
    print("your right")
else:
    print("your wrong")