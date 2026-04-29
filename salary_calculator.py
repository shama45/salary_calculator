# Salary After Tax Calculator

print("Hello! This program calculates your salary after tax.")

salary = float(input("Enter your monthly salary: "))
tax_percent = float(input("Enter tax percentage: "))

if salary < 0:
    print("Salary cannot be negative.")
elif tax_percent < 0 or tax_percent > 100:
    print("Tax percentage must be between 0 and 100.")
else:
    tax_amount = salary * tax_percent / 100
    final_salary = salary - tax_amount

    print("\n--- Result ---")
    print("Monthly salary:", round(salary, 2))
    print("Tax percentage:", str(round(tax_percent, 2)) + "%")
    print("Tax amount:", round(tax_amount, 2))
    print("Salary after tax:", round(final_salary, 2))