try:
    total_due = float(input("Enter the total amount due: "))
    amount_paid = float(input("Enter the amount paid by the customer: "))
    if amount_paid > total_due:
        print("The customer has overpaid!")
        extra = amount_paid - total_due
        print("Return amount:", extra)
    else:
        remaining = total_due - amount_paid
        print("Remaining amount due:", remaining)
except ValueError:
    print("Invalid input! Please enter numbers only.")