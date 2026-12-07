import re

sample_text = """
Contact: alex@example.com
Phone: +91 9876543210
Date: 07-12-2026
Another email: support.team@mail.org
Phone: 98765 43210
Date: 2026/12/07
"""

email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
phone_pattern = r"(?<!\w)(?:\+?\d{1,3}[- ]?)?\d{5}[- ]?\d{5}(?!\w)"
date_pattern = r"\b(?:\d{2}[-/]\d{2}[-/]\d{4}|\d{4}/\d{2}/\d{2})\b"

print("Emails:")
for email in re.findall(email_pattern, sample_text):
    print(email)

print("\\nPhone numbers:")
for phone in re.findall(phone_pattern, sample_text):
    print(phone)

print("\\nDates:")
for date in re.findall(date_pattern, sample_text):
    print(date)
