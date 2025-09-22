def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    if y==0:
        return "Error:cannot divide by zero."
    return x/y

def main():
    print("----Operations-----\n")
    print("Enter '+' for addition")
    print("Enter '-' for subtraction")
    print("Enter '*' for multiplication")
    print("Enter '/' for division")
    print("Enter 'E' for exit")

    while True:
        choice=input("Enter your choice: ")
        if choice.capitalize()=='E':
            print("Thank you for using the calculator.See you next time!")
            break
        if choice not in ['+','-','*','/']:
            print("Invalid operation.Try again")
            continue

        try:
            num1=float(input("Enter the first number: "))
            num2=float(input("Enter the second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        if choice=='+':
            result=add(num1, num2)
        elif choice=='-':
            result=subtract(num1, num2)
        elif choice=='*':
            result=multiply(num1, num2)
        elif choice=='/':
            result=divide(num1, num2)

        print(f"Result: {result}")

main()
