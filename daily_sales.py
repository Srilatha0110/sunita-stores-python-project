
# Daily Sales Counter

def daily_sales():

    print("SUNITHA STORES - DAILY SALES")

    try:
        cash = float(input("Enter cash sales: "))
        card = float(input("Enter card sales: "))
        upi = float(input("Enter UPI sales: "))

        if cash < 0 or card < 0 or upi < 0:
            print("Sales cannot be negative.")
            return

        total = cash + card + upi

        print("\nDAILY SALES REPORT")
        print("------------------")
        print("Cash Sales:", cash)
        print("Card Sales:", card)
        print("UPI Sales:", upi)
        print("Total Sales:", total)

        if total == 0:
            print("No sales recorded today.")

    except ValueError:
        print("Invalid input. Please enter numbers only.")


daily_sales()
