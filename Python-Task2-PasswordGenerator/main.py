import secrets
import string

def generate_password(length, use_digits, use_symbols):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    return ''.join(secrets.choice(characters) for _ in range(length))


def main():
    print("=" * 40)
    print("     VINAY PASSWORD GENERATOR")
    print("=" * 40)

    try:
        length = int(input("Enter password length (8-64): "))

        if not 8 <= length <= 64:
            print("Please enter a length between 8 and 64.")
            return

        use_digits = input("Include numbers? (yes/no): ").lower() == "yes"
        use_symbols = input("Include symbols? (yes/no): ").lower() == "yes"

        password = generate_password(length, use_digits, use_symbols)

        print("\nGenerated Password:", password)
        print("Password generated successfully!")

    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()