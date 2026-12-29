#Q7.
def main():
    words = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

    result = list(filter(lambda x: len(x) > 5, words))

    print("Strings with length greater than 5:", result)

if __name__ == "__main__":
    main()
