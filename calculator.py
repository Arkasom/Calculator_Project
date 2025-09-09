""" TASK ---> Build A Simple Calculator

Problem Statement: 
Develop a simple command-line calculator that performs basic arithmetic operations (addition, subtraction, multiplication, division).

Objectives:
1. Set up a Python script to handle user input.
2. Implement functions for each arithmetic operation.
3. Ensure the calculator can handle invalid input gracefully.

"""

def inputFunc():
    while(True):
        try:
            num1 = int(input("Enter First Number:"))
            num2 = int(input("Enter Second Number:"))
        except ValueError:
            print('Wrong Input Value!Try Again..')
        else:
            return num1,num2

def addition():
    firstNum,secondNum = inputFunc()
    print(f"The addition of two numbers is {firstNum+secondNum}")

def subtraction():
    firstNum,secondNum = inputFunc()
    print(f"The subtraction of two numbers is {firstNum-secondNum}")

def multiplication():
    firstNum,secondNum = inputFunc()
    print(f"The multiplication of two numbers is {firstNum*secondNum}")

def division():
    while(True):
        try:
            firstNum,secondNum = inputFunc()
            result = firstNum/secondNum
        except ZeroDivisionError:
            print("Zero Division Error!!Try Again")
        else:
            print(f"The division of two numbers is {result:.2f}")
            break


if __name__=='__main__':
    print("-------Options------")
    while(True):
        choice = int(input("Press 1. Addition\nPress 2. Subtraction\nPress 3. Multiplication\nPress 4. Division\nPress 5. Exit\n------------------------\nEnter Your Choice-->"))
        if choice == 1:
            addition()
        elif choice == 2:
            subtraction()
        elif choice == 3:
            multiplication()
        elif choice == 4:
            division()
        elif choice == 5:
            print("Exiting...")
            break
        else:
            print("Wrong Choice!! Try Again..")
