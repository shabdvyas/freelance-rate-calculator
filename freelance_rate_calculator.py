"""Freelance Rate Calculator — turn a salary goal into an hourly rate."""
import sys


def hourly_rate(target_salary, billable_hours, expenses, tax_pct):
    total_needed = target_salary + expenses
    gross_needed = total_needed / (1 - tax_pct / 100)
    return gross_needed / billable_hours


def demo():
    rate = hourly_rate(600000, 1000, 60000, 10)
    print("=== Freelance Rate Calculator (demo) ===")
    print("Target salary: Rs 6,00,000/year")
    print("Billable hours: 1,000/year | Expenses: Rs 60,000 | Tax: 10%")
    print(f"Hourly rate: Rs {rate:,.0f}/hour")
    print(f"Day rate (8h): Rs {rate * 8:,.0f}/day")
    print(f"Project rate (40h): Rs {rate * 40:,.0f}")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Freelance Rate Calculator ===")
    salary = float(input("Target yearly income (Rs): "))
    hours = float(input("Billable hours per year (e.g. 1000): "))
    expenses = float(input("Yearly business expenses (Rs): ") or 0)
    tax = float(input("Tax rate (%): ") or 0)
    rate = hourly_rate(salary, hours, expenses, tax)
    print(f"\nCharge at least: Rs {rate:,.2f}/hour")
    print(f"Day rate (8 hours): Rs {rate * 8:,.2f}")
    print(f"Weekly rate (40 hours): Rs {rate * 40:,.2f}")
    print("Tip: add 20% buffer for unpaid admin and holidays.")


if __name__ == "__main__":
    main()
