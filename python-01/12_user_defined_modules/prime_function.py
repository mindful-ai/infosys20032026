# Write a function checkprime which returns True if the number is prime and False otherwise
def checkprime(n):
    for i in range(2, n):
        if (n % i == 0):
            return False
    return True

print("prime_function.py __name__", __name__)
if __name__ == "__main__":
    print("Prime test code")
    n = int(input("Enter a number: "))
    if(checkprime(n)):
        print("The number is prime")
    else:
        print("The number is  not prime")