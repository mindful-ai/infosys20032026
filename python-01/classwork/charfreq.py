# Write a program to input text from the user
# Print the character frequency map
# -> apples
# {'a': 1, 'p': 2, 'l': 1, 'e': 1, 's': 1}

# Input
text = input("Enter your text: ")

# Process
chfrequency = {}
for ch in text:
    if ch in chfrequency.keys():
        chfrequency[ch] = chfrequency[ch] + 1
    else:
        chfrequency[ch] = 1

# Output
print("Character Frequency: ", chfrequency)