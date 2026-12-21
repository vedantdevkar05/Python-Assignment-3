from sys import getsizeof

Value = input("Enter any value : ")

print("Value is :", Value)
print("Data type is :", type(Value))
print("Memory address is :", id(Value))
print("Size in bytes is :", getsizeof(Value))