# input

n = int(input("Enter number of values to generate: "))

# process

fv = []

a = 0
b = 1

fv.append(a)
fv.append(b)
for i in range(n - 2):
    t = a + b
    fv.append(t)
    a = b
    b = t

# output

print("Fibonacci values: ")
for v in fv:
    print(v, end = ", ")
    