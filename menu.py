class MenuItem:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.item_id}. {self.name} - ₹{self.price}"


class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def display_menu(self):
        for item in self.items:
            print(item)

    def get_item_by_id(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None

    def load_from_file(self, filename="menu.txt"):
        try:
            with open(filename, "r") as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 3:
                        item_id, name, price = parts
                        self.add_item(MenuItem(int(item_id), name, float(price)))
        except FileNotFoundError:
            print("Menu file not found.")

    def save_to_file(self, filename="menu.txt"):
        with open(filename, "w") as f:
            for item in self.items:
                f.write(f"{item.item_id},{item.name},{item.price}\n")