from functools import reduce

def main():
    numbers = [10, 20, 30, 40, 50]

    result = reduce(lambda x, y: x + y, numbers)

    print("Addition of elements:", result)

if __name__ == "__main__":
    main()