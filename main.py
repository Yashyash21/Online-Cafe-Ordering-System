from user import Customer, UserAccount
from menu import Menu
from order import Order
from payment import Payment

# Setup
menu = Menu()
menu.load_from_file()

print("Welcome to the Online Café")

users = UserAccount.load_users()

while True:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Login successful.")
        customer = Customer(username, password)
        break
    else:
        print("User not found or incorrect password.")
        choice = input("Do you want to register? (yes/no): ").strip().lower()
        if choice == "yes":
            UserAccount.save_user(username, password)
            print("Registration successful. You can now login.")
            users = UserAccount.load_users()  # Reload users after registration
        else:
            print("Please try logging in again.")

payment = Payment()
order = Order()
                   
while True: 
    menu.display_menu()
    item_id = int(input("Enter item ID to order (0 to finish): "))
    if item_id == 0:
        break
    item = menu.get_item_by_id(item_id)
    if item:
        qty = int(input(f"Enter quantity for {item.name}: "))
        order.add_item(item, qty)
    else:
        print("Invalid item ID")

total = order.display_order()
confirm = input("Confirm order? (yes/no): ")
if confirm.lower() == 'yes':
    payment.process_payment(total)
    order.save_order_to_file(total)
else:
    print("Order cancelled.")
