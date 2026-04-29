print("Simple Calculator")
print("Enter 'quit' to exit")
while True:
    num1 = input("First number: ")
    if num1.lower() == 'quit':
        break
    
    operation = input("Operation (+ - * /): ")
    num2 = input("Second number: ")
    
    try:
        num1 = float(num1)
        num2 = float(num2)
        
        if operation == '+':
            print(num1 + num2)
        elif operation == '-':
            print(num1 - num2)
        elif operation == '*':
            print(num1 * num2)
        elif operation == '/':
            if num2 != 0:
                print(num1 / num2)
            else:
                print("Error: Can't divide by 0")
        else:
            print("Use +, -, *, / only")
            
    except ValueError:
        print("Enter valid numbers!")
    
    print()