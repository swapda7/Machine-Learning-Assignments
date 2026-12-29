from functools import reduce

def main():
    numbers = [10, 50, 20, 40, 30]

    result = reduce(lambda x, y: x if x > y else y, numbers)

    print("Maximum number:", result)

if __name__ == "__main__":
    main()