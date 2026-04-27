def add_one(lst):
    num = int("".join(map(str, lst)))
    num = num + 1
    return list(map(int, str(num)))

# Taking input from user
user_input = input("Enter digits separated by space: ")
lst = list(map(int, user_input.split()))

# Output
print(add_one(lst))