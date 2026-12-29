def main():
    numbers = [1, 2, 3, 4, 5]

    result = list(map(lambda x: x * x, numbers))

    print("Square of numbers:", result)

if __name__ == "__main__":
    main()