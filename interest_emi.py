
print("SIMPLE INTEREST CALCULATOR")

p = float(input("Enter principal amount: "))
r = float(input("Enter annual interest rate: "))
t = float(input("Enter time in years: "))

si = (p * r * t) / 100

print(f"Simple Interest: Rs. {si:.2f}")
print(f"Total Amount: Rs. {p + si:.2f}")


print("\nEMI CALCULATOR")

loan = float(input("Enter loan amount: "))
rate = float(input("Enter annual interest rate: "))
years = int(input("Enter loan period in years: "))

monthly_rate = rate / (12 * 100)
months = years * 12

if monthly_rate == 0:
    emi = loan / months
else:
    emi = (loan * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)

print(f"Monthly EMI: Rs. {emi:.2f}")
print(f"Total Payment: Rs. {emi * months:.2f}")
