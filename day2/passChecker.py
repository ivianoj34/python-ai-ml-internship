
password = input("Enter your password: ")

length = len(password) >= 8
digit = False
uppercase = False
special = False

for ch in password:
    if ch.isdigit():
        digit = True
    elif ch.isupper():
        uppercase = True
    elif not ch.isalnum():
        special = True

if length and digit and uppercase and special:
    print("Strong Password")
elif length and (digit or uppercase or special):
    print("Medium Password")
else:
    print("Weak Password")
