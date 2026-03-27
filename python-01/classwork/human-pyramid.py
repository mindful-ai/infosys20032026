'''
Problem Statement
Consider that the human tower is to be performed on a stage and the stage has a maximum weight limit. 

Write a python program to find the maximum number of people at the base level such that the total weight of tower does not exceed the maximum weight limit of the stage. 

Assume that:
1. Each person weighs 50 kg 
2. There will always be odd number of men at the base level of the human tower.

'''
def human_pyramid(n):
    # Recursive function to calculate total people
    if n <= 0:
        return 0
    return n + human_pyramid(n - 2)


def find_maximum_people(max_weight):
    no_of_people = 0
    base = 1  # start with smallest odd number
    
    while True:
        total_people = human_pyramid(base)
        total_weight = total_people * 50
        
        if total_weight > max_weight:
            break
        
        no_of_people = base
        base += 2  # move to next odd number
    
    return no_of_people


# Test cases
max_people = find_maximum_people(1000)
print(max_people)

'''
For max_weight = 1000:

Base = 5 → pyramid = 5 + 3 + 1 = 9 people → 450 kg 
Base = 7 → pyramid = 7 + 5 + 3 + 1 = 16 people → 800 kg 
Base = 9 → pyramid = 9 + 7 + 5 + 3 + 1 = 25 people → 1250 kg 

So result = 7


'''