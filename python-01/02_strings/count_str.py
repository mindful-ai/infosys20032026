# Write a program to input text from the user
# Print the number of time each vowel appears in the text
# "apples"
# A -> 1, E -> 1, I -> 0, O -> 0, U -> 0

# Input
text = input("Enter your text: ")

# Process
text = text.lower()

# Output
print("a -> {0}, e -> {1}, i -> {2}, o -> {3}, u -> {4}".format(\
        text.count('a'), \
        text.count('e'), \
        text.count('i'), \
        text.count('o'), \
        text.count('u'), \
      ))