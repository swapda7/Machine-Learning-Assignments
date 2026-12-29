#Q.10
def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num3 = int(input("Enter third number: "))

    result = lambda x, y, z: x if x >= y and x >= z else (y if y >= z else z)

    print("Largest number is:", result(num1, num2, num3))

if __name__ == "__main__":
    main()
