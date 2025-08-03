# class Payment:
#     def process_payment(self, amount):
#         method = input("Select payment method (cash/card/upi): ")
#         print(f"Processing {method} payment of ₹{amount}...")
#         print("Payment successful!")

class Payment:
    def process_payment(self, amount):
        print("\n--- Payment Options ---")
        print("1. Cash")
        print("2. Card")
        print("3. UPI")
        
        while True:
            choice = input("Select payment method (1/2/3): ").strip()
            if choice == "1":
                self.cash_payment(amount)
                break
            elif choice == "2":
                self.card_payment(amount)
                break
            elif choice == "3":
                self.upi_payment(amount)
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

    def cash_payment(self, amount):
        print(f"Please pay ₹{amount} in cash at the counter.")
        print("Payment successful (Cash).\n")

    def card_payment(self, amount):
        card_number = input("Enter card number (XXXX-XXXX-XXXX-XXXX): ")
        cvv = input("Enter CVV: ")
        print(f"Processing card payment of ₹{amount}...")
        print("Payment successful (Card).\n")

    def upi_payment(self, amount):
        upi_id = input("Enter your UPI ID: ")
        print(f"Sending payment request to {upi_id} for ₹{amount}...")
        print("Payment successful (UPI).\n")
