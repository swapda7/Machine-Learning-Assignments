#Q.10
def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    result = len(list(filter(lambda x: x % 2 == 0, numbers)))

    print("Count of even numbers:", result)

if __name__ == "__main__":
    main()