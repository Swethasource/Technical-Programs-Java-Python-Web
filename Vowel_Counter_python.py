text = input("Enter a sentence: ")
vowels = "aeiou"
count = sum(1 for char in text.lower() if char in vowels)

print("Number of vowels:", count)
