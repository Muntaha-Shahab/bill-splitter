
from decimal import Decimal, ROUND_HALF_UP


def money(amount):
    """Round an amount to two decimal places."""
    return amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def bill_splitter():
    print("\n================================")
    print("       BILL SPLITTER")
    print("================================")

    try:
        bill = Decimal(input("Enter bill amount (Rs): "))
        people = int(input("Enter number of people: "))

        if not bill.is_finite() or bill <= 0:
            print("Error: Bill must be a positive amount.")
            return

        if people <= 0:
            print("Error: Number of people must be positive.")
            return

        # Tax calculation
        tax_rate = Decimal("0.16")
        tax = money(bill * tax_rate)

        bill_after_tax = bill + tax

        # Tip calculation AFTER sales tax
        tip_rate = Decimal("0.10")
        tip = money(bill_after_tax * tip_rate)

        # Final bill
        final_bill = money(bill_after_tax + tip)

        # Divide equally
        exact_share = final_bill / people
        rounded_share = money(exact_share)

        total_collected = rounded_share * people
        difference = money(final_bill - total_collected)

        # Display results
        print("\n========== BILL SUMMARY ==========")
        print(f"Original Bill:       Rs {money(bill)}")
        print(f"Sales Tax (16%):     Rs {tax}")
        print(f"Bill After Tax:      Rs {money(bill_after_tax)}")
        print(f"Tip (10%):           Rs {tip}")
        print("----------------------------------")
        print(f"Final Bill:          Rs {final_bill}")
        print("----------------------------------")
        print(f"Number of People:    {people}")
        print(f"Exact Share:         Rs {exact_share}")
        print(f"Rounded Share:       Rs {rounded_share}")
        print(f"Total Collected:     Rs {money(total_collected)}")
        print(f"Rounding Difference: Rs {difference}")
        print("==================================")

    except (ValueError, ArithmeticError):
        print("Error: Please enter valid numerical values.")


if __name__ == "__main__":
    bill_splitter()
