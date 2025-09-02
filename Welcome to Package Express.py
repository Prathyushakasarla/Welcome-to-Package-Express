# Welcome message
print("Welcome to Package Express. Please follow the instructions below.")

# Prompt user for package weight
weight = float(input("Please enter the package weight: "))

# Check if package is too heavy
if weight > 50:
    print("Package too heavy to be shipped via Package Express. Have a good day.")
    exit()  # End program if weight exceeds limit

# Prompt user for package dimensions
width = float(input("Please enter the package width: "))
height = float(input("Please enter the package height: "))
length = float(input("Please enter the package length: "))

# Calculate total dimensions
dimensions_total = width + height + length

# Check if package is too big
if dimensions_total > 50:
    print("Package too big to be shipped via Package Express.")
    exit()  # End program if dimensions exceed limit

# Calculate shipping quote
# Multiply dimensions together, then by weight, then divide by 100
quote = (width * height * length * weight) / 100

# Format the quote as a dollar amount with 2 decimal places
formatted_quote = "${:.2f}".format(quote)

# Display the shipping quote to the user
print(f"Your estimated total for shipping this package is: {formatted_quote}")
print("Thank you!")
