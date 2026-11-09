# ==============================================================================
# TASK 2: BIG NUMBER ARITHMETIC (Addition)
# ==============================================================================

# BLOCK 1: THE BIG NUMBER ADDITION FUNCTION
# Lab Instruction: "Implement arithmetic operations (addition) for arbitrarily 
# large numbers represented as strings, simulating manual column-by-column addition 
# without overflowing standard computer number boxes."
def add_large_numbers(num1, num2):
    # Set pointers to the very last character (the rightmost ones column) of each string
    i = len(num1) - 1
    j = len(num2) - 1
    
    # Initialize our carry box to 0 (because no extra tens have been carried over yet)
    carry = 0
    
    # Open an empty basket list to store our answer digits one by one
    result = []
    
    # Loop column-by-column from right to left as long as there are still digits 
    # left in either number OR a leftover carry number to write down.
    while i >= 0 or j >= 0 or carry > 0:
        # Grab the current digit; if we run out of characters on one side, treat it as 0
        digit1 = int(num1[i]) if i >= 0 else 0
        digit2 = int(num2[j]) if j >= 0 else 0
        
        # Add the two column digits plus any carry from the previous column
        total = digit1 + digit2 + carry
        
        # Calculate the new carry for the next column using integer division (e.g., 14 // 10 = 1)
        carry = total // 10
        
        # Keep only the final single digit for this column using modulo (e.g., 14 % 10 = 4)
        current_digit = total % 10
        
        # Convert the math number into a text string using str() and drop it into our basket
        result.append(str(current_digit))
        
        # Move both pointers one step to the left to get ready for the next column
        i -= 1
        j -= 1
        
    # Since we collected our digits from right to left, the answer is backwards. 
    # Reverse the list ([::-1]) and glue the text pieces together into a final clean string.
    return "".join(result[::-1])


# ==============================================================================
# PROGRAM EXECUTION (Testing the Big Number Addition Machine)
# ==============================================================================
large_num_1 = "987654321987654321"
large_num_2 = "123456789123456789"

sum_result = add_large_numbers(large_num_1, large_num_2)
print(f"The sum is: {sum_result}")