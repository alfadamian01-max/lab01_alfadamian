# ==============================================================================
# TASK 1: GOLDBACH'S CONJECTURE VERIFICATION
# Lab 4 completed
# ==============================================================================

# BLOCK 1: THE PRIME CHECKER FUNCTION
# Lab Instruction: "Implement a function that determines whether a number is prime, 
# without using libraries that solve this problem directly."
def is_prime(num):
    if num < 2:
        return False
    # Square root optimization: We only loop up to the square root limit (+ 1) 
    # because every composite factor has a matching pair at or below the square root.
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


# BLOCK 2: THE GOLDBACH PAIR MATCHMAKER FUNCTION
# Lab Instruction: "Verify Goldbach's conjecture for an even natural number n > 2 
# by displaying all distinct pairs of prime numbers (p, q) such that p + q = n and p <= q."
def find_goldbach_pairs(user_input):
    # We only loop up to the halfway point (user_input // 2) to ensure p <= q 
    # and prevent duplicate or backward-flipped pairs (like 3+7 vs 7+3).
    for p in range(2, user_input // 2 + 1):
        q = user_input - p
        # Check if both numbers in our pair are pure primes using Block 1's function
        if is_prime(p) and is_prime(q):
            print(f"{p} + {q} = {user_input}")


# BLOCK 3: KEYBOARD INPUT & VALIDATION GUARD
# Lab Instruction: "Read an even natural number (n > 2) from the keyboard" 
# while protecting the program from crashing if the user types odd numbers or letters.
while True:
    try:
        user_input = int(input("Enter an even number greater than 2: "))
        # Check strict lab rules: must be greater than 2 AND a clean even number (% 2 == 0)
        if user_input > 2 and user_input % 2 == 0:
            break  # Exit the infinite loop once a valid number is given!
        else:
            print("Oops! That must be an even number strictly greater than 2.")
    except ValueError:
        # Catch text/letter errors safely without crashing the program
        print("Error: Please type a valid whole number.")


# ==============================================================================
# PROGRAM EXECUTION (Pressing the ON button)
# ==============================================================================
find_goldbach_pairs(user_input)
