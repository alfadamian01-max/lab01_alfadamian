def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def find_goldbach_pairs(user_input):
    for p in range(2, user_input // 2 + 1):
        q = user_input - p
        if is_prime(p) and is_prime(q):
            print(f"{p} + {q} = {user_input}")


while True:
    try:
        user_input = int(input("Enter an even number greater than 2: "))
        if user_input > 2 and user_input % 2 == 0:
            break
        else:
            print("Oops! That must be an even number strictly greater than 2.")
    except ValueError:
        print("Error: Please type a valid whole number.")

find_goldbach_pairs(user_input)