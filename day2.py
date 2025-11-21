# Multiline string for header
header = "***** BOOKSTORE RECEIPT *****\nDATE: 21-11-2025\n--------------------------------\n"

# Item details using {} placeholders with format()
item1 = "BOOK: {}\tPRICE: ₹{}\n".format("Python Basics", 450)
item2 = "BOOK: {}\tPRICE: ₹{}\n".format("Data Science Intro", 600)

# Calculate total
total_price = 450 + 600
total_line = "TOTAL:\t₹{}\n".format(total_price)

# Thank-you message
thank_you = "\nTHANK YOU FOR SHOPPING WITH US!"

# Concatenate full receipt
receipt = header + item1 + item2 + total_line + thank_you

# Display in uppercase
print(receipt.upper())

