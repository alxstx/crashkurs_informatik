# Einfacher Counter
i = 0
while i < 3:
    print(i)
    i += 1

# Typisch für Nutzeranfragen benutzt
answer = ""
while answer != "yes":
    answer = input("Type 'yes' to continue: ")

# Beware of endless loops!
while True:
    print("endless")
    break



# Iteration durch Liste
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit, end=", ")
print()

# Iteration mit range()
for i in range(5):  # 0 to 4
    print(i, end=", ")
print()

# String are iterable (eigentlich eine List von chars)
for char in "hello":
    print(char, end=" ")
print()

