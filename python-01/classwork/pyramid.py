# Write a program to print a character pyramid for a given character and number of rows.


'''
Enter a character: *
Enter number of rows: 3
          
          *
        * * *
      * * * * *          
'''

# input

ch = input("Enter the charecter: ")
rows = int(input("Enter the height of the pyramid: "))

# process
# output

print("\n\n")

buffer = 5
spaces = rows
rowid  = 1
while rows > 0:
    print(' ' * (buffer + spaces), end='')
    print(ch *(rowid * 2 - 1))
    rowid += 1
    spaces -= 1
    rows -= 1

