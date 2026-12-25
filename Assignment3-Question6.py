import sys
user_in = input("Enter a value: ")

print("Data Type:", type(user_in))
print("Memory Address:", id(user_in))
print("Size in bytes:", sys.getsizeof(user_in))
