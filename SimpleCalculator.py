#function for addition
def add(a,b):
    return a + b
#Function  for substraction
def subtract(a,b):
    return a - b
#function multiplication
def multiply(a,b):
    return a * b
#Function for division
def divide(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    else:
        return a / b

#main program
def main():
    # Get user inputs
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second umber: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        return #exit if inpuut is not a number
    
    #Display menu for operation
    print("\nSelect the operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice (1/2/3/4) :")

    #Perform operation based on choice
    if choice == '1':
        result = add(num1, num2)
        print(f"The result of {num1} + {num2} is: {result}")
    elif choice == '2':
        result = subtract(num1, num2)
        print(f"The result of {num1} - {num2} is: {result}")
    elif choice == '3':
        result = multiply(num1, num2)
        print(f"The result of {num1} * {num2} is: {result}")
    elif choice == '4':
        result = divide(num1, num2)
        if isinstance(result, str): #Check if it's an error message
            print(result) 
        else:
            print(f"the result of {num1} / {num2} is: {result}")
    else:
        print("Error : Invalid Choice. please select a number between 1 and 4.")
    print("\nThank you for using the calculator!")

if __name__ == "__main__":
    main()
