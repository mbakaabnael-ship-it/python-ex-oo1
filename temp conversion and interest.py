# Fahrenheit to Celsius Converter

T_f = float(input("Enter temperature in Fahrenheit: "))

T_c = 5 * (T_f - 32) / 9

print("Temperature in Celsius:", T_c)



# Assign data to variables
principal = 172000
boe_rate = 2.25
extra_rate = 1.49

# Calculate total annual interest rate
total_rate = boe_rate + extra_rate

# Calculate monthly interest payment
interest = principal * (total_rate / 100) / 12

print("Monthly interest payment:", interest)