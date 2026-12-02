
# 1. Palindrome Checker
text = input("Enter a string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")


# 2. Vowel Counter
text = input("\nEnter a string: ")
count = 0

for ch in text:
    if ch.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)


# 3. Reverse Words
sentence = input("\nEnter a sentence: ")

words = sentence.split()
words.reverse()

print("Reversed words:", " ".join(words))


# 4. Clean Messy Text
text = input("\nEnter messy text: ")

text = text.strip()
text = text.title()

print("Cleaned text:", text)