# prime_checker.py
def prime_checker():
    print("Prime Number Checker (type 'exit' to quit)")
    while True:
        user_input = input("Enter a number:")
        if user_input.lower() == "exit":
            print("Goodbye")
            break
        if not user_input.isdigit():
            print("Please enter a valid number.")
            continue
        num = int(user_input)
        if num <= 1:
            print(f"{num} is NOT a prime number.")
        else:
            is_prime = True
            for i in range(2, int(num **0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
                if is_prime:
                    print(f"{num} is prime number.")
                else:
                    print(f"{num} is NOT a prime number.")
                    # Run it
                    prime_checker()