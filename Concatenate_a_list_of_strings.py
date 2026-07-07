def concatestr(strings, delimiter):
    # Ensure the delimiter properly concatenates strings
    return delimiter.join(strings)

# Read input
N = int(input("Number of strings").strip())  # Number of strings
strings = [input().strip() for _ in range(N)]  # List of strings
delimiter = input().strip()  # Delimiter to concatenate strings
print(concatestr(strings, delimiter))
