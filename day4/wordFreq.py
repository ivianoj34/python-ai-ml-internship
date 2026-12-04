from collections import Counter

paragraph = input("Enter a paragraph: ")

words = paragraph.lower().split()

frequency = Counter(words)

print("\nWord Frequencies:")

for word, count in frequency.items():
    print(word, ":", count)

print("\nTop 5 Words:")

for word, count in frequency.most_common(5):
    print(word, ":", count)