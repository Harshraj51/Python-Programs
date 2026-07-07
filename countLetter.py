#count letter using spllit metohad
word = " hello worl0"
print(len(word))  # Count total letters including spaces
print(len(word.split()))
print(len(word.split()[0]))  # Count letters in the first word
print(len(word.split()[1]))  # Count letters in the second word
print(len(word.split()[0]) + len(word.split()[1]))  # Total count of
# letters in the first two words