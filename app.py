import argparse
import finance_tools as ft

def main():
    p = argparse.ArgumentParser(description="Simple Finance Calculator")
    p.add_argument("--mode", choices=["interest", "loan", "savings"], required=True)
    p.add_argument("--principal", type=float, help="Principal amount (interest/loan)")
    p.add_argument("--rate", type=float, required=True, help="Annual interest rate (%)")
    p.add_argument("--years", type=int, required=True, help="Number of years")
    p.add_argument("--monthly", type=float, help="Monthly saving amount (savings mode)")
    args = p.parse_args()

    if args.mode == "interest":
        if args.principal is None:
            raise SystemExit("--principal is required for interest mode")
        result = ft.compound_interest(args.principal, args.rate, args.years)
        print(f"Compound Amount: ${result:.2f}")

    elif args.mode == "loan":
        if args.principal is None:
            raise SystemExit("--principal is required for loan mode")
        result = ft.loan_payment(args.principal, args.rate, args.years)
        print(f"Monthly Loan Payment: ${result:.2f}")

    elif args.mode == "savings":
        if args.monthly is None:
            raise SystemExit("--monthly is required for savings mode")
        result = ft.savings_projection(args.monthly, args.rate, args.years)
        print(f"Savings after {args.years} years: ${result:.2f}")

if __name__ == "__main__":
    main()