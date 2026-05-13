class Phone:
    company = "Samsung"

    def __init__(self, model, color, memory, price):
        self.model = model
        self.color = color
        self.memory = memory
        self.price = price

    def show_phone(self):
        print(f"Model: {self.model}")
        print(f"Color: {self.color}")
        print(f"Memory: {self.memory}")
        print(f"Price: {self.price}")

    def change_color(self, new_color):
        self.color = new_color

    def increase_price(self, money):
        self.price += money


p1 = Phone("S24", "Black", "256GB", 1200)
p2 = Phone("A55", "White", "128GB", 500)

p1.show_phone()
p2.show_phone()

p1.change_color("Blue")
p1.increase_price(100)

p2.change_color("Red")
p2.increase_price(50)

p1.show_phone()
p2.show_phone()
