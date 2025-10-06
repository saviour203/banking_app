# email_slicer.py
def email_slicer():
    email = input("enter your email:")

    try:
        username, domain = email.split("@")
        print(f"domain: {domain}")
    except ValueError:
        print("invalid email format.")
        # Run it
        email_slicer()
        