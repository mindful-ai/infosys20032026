# A person wants to double an amount for a given rate of interest
# Calculate how much time is required to double the amount

'''
principal = 10000
interestpa = 12%
How many years are required to double the principal?

'''

# inputs

principal = float(input("Enter the principal amount: "))
interestpa = float(input("Enter the rate of interest pa: "))

# process

target = principal * 2
years = 0
currentAmount = principal

while currentAmount < target:
    currentAmount += currentAmount * (interestpa / 100)
    years += 1

# output

print("Number of years to double: ", years)