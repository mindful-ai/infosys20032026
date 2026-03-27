# Program to determine if a number is prime or not

n = int(input("Enter a number: "))


# --------------------------------- Start of task

if n > 0:
    prime = True
    for i in range(2, n):
        if(n % i == 0):
            prime = False
            break
else:
    prime = 'Invalid'

# --------------------------------- End of task

if(prime == True):
    print("Then number is prime")
elif (prime == False):
    print("The number is not prime")
else:
    print("Invalid Input")