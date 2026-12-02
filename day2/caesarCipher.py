
text = input("Enter your message: ")
shift = int(input("Enter shift value: "))

choice = input("Enter E for Encrypt or D for Decrypt: ")

result = ""

if choice.upper() == "E":
    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                result += chr((ord(ch) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(ch) - 97 + shift) % 26 + 97)
        else:
            result += ch

    print("Encrypted Message:", result)

elif choice.upper() == "D":
    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                result += chr((ord(ch) - 65 - shift) % 26 + 65)
            else:
                result += chr((ord(ch) - 97 - shift) % 26 + 97)
        else:
            result += ch

    print("Decrypted Message:", result)

else:
    print("Invalid Choice")
