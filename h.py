def calculate_emi(principal, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12
    emi = (
        principal * monthly_rate * (1 + monthly_rate) ** months
    ) / (
        (1 + monthly_rate) ** months - 1
    )
    return emi


def main():
    print("=== Loan EMI Calculator ===\n")
    principal = float(input("Enter loan amount: ₹"))
    rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter loan duration (years): "))
    emi = calculate_emi(principal, rate, years)
    print(f"\n💰 Monthly EMI: ₹{emi:.2f}")


if __name__ == '__main__':
    main()
