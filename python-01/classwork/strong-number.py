# Example for Procedural Decomposition

def factorial(number):
    if(number < 1):
        return 1
    else:
        return number * factorial(number - 1)

def factIndividualNumbers(n):
    N = [int(i) for i in str(n)]
    sum = 0
    for number in N:
        sum += factorial(number)
    return sum

def find_strong_numbers(num_list):
    strongNumbers = []
    for number in num_list:
        if(factIndividualNumbers(number) == number):
            strongNumbers.append(number)
    return strongNumbers

print(factorial(5))
print(factIndividualNumbers(145))
num_list=[145,375,100,2,10]
strong_num_list=find_strong_numbers(num_list)
print(strong_num_list)