
from datetime import datetime

name = input("Enter your name: ")

hour = datetime.now().hour

if hour < 12:
    print("Good Morning,", name)
elif hour < 17:
    print("Good Afternoon,", name)
else:
    print("Good Evening,", name)

print("Welcome! Have a great day!")
