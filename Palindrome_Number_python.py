number = input("Enter a number: ").strip()

if number.isdigit():
    print("Palindrome" if number == number[::-1] else "Not a palindrome")
else:
    print("Please enter a non-negative whole number.")
