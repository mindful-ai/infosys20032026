# Write a program to get the temperature from the user
# convert it to farenheit

# input
temp_c = float(input("Enter temperature in Celcius: "))
#temp_c = float(temp_c)

# process
temp_f = temp_c * 1.8 + 32

# output
print("Temperature in Farenheit: {}".format(temp_f))