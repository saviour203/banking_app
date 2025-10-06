# palindrome_checker.py
def palindrome_checker():
    print("Palindrome Checker (type exit to quit)")
    while True:
        text = input("Enter a word or sentence: ")
        if text.lower() == "exit":
            print("Goodbye")
            break
        # Rmove spaces and punctuation, make a lowercase
        cleaned = "".join(ch.lower()for ch in text if ch.isalnum())
        if cleaned == cleaned[::-1]:
            print(f" '{text}' is a palindrome!")
        else:
            print(f" '{text}' is NOT a palindrome.")
            # Run it
            palindrome_checker()
            