def add(x,y):
    return x + y
def subtract(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    if y == 0:
        raise ValueError("cannot divide by zero")
    return x / y
def main():
    print("select operation:")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")
    try:
        choice = input("enter choice(1/2/3/4): ")
    except ValueError:
        print("invalid input. please enter a number.")
        return

    num1 = float(input("enter first number: "))
    num2 = float(input("enter second number: "))
    if choice == '1':
        print(f"Result: {add(num1, num2)}")
    elif choice == '2':
        print(f"Result: {subtract(num1, num2)}")
    elif choice == '3':
        print(f"Result: {multiply(num1, num2)}")
    elif choice == '4':
        try:
            print(f"Result: {divide(num1, num2)}")
        except ValueError as e:
            print("Error:", e)
        except Exception as e:
            print("an unexpected error occured:",e)
if __name__ == "__main__":
    main()