
class Order:
    def __init__(self):
        self.ordered_items = []

    def add_item(self, item, quantity):
        self.ordered_items.append((item, quantity))

    def display_order(self):
        total = 0
        print("\n--- Your Order ---")
        for item, qty in self.ordered_items:
            cost = item.price * qty
            print(f"{item.name} x {qty} = ₹{cost}")
            total += cost
        print(f"Total: ₹{total}")
        return total

    def save_order_to_file(self, total, filename="orders.txt"):
        with open(filename, "a",encoding="utf-8") as file:
            
            for item, qty in self.ordered_items:
                cost = item.price * qty
                file.write(f"{item.name} x {qty} = ₹{cost}\n")
            file.write(f"Total: ₹{total}\n------------------------\n")