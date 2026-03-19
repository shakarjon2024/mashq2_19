class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

        if price <= 0:
            raise ValueError("Narx 0 dan baland bo'lishi kerak!")
        if quantity < 0:
            raise ValueError("Miqdor manfiy bo'lishi mumkin emas!")

    def total_price(self):
        return self.price * self.quantity

    def sell(self, amount):
        if amount > self.quantity:
            raise ValueError(f"Omborda yetarli mahsulot yo'q! (Mavjud: {self.quantity})")
        self.quantity -= amount
        print(f"{amount} ta {self.name} sotildi.")

    def restock(self, amount):
        self.quantity += amount
        print(f" {self.name} zahirasi {amount} ga oshirildi.")


p1 = Product("Laptop", 1200, 5)
p2 = Product("Telefon", 800, 10)
p3 = Product("Monitor", 300, 15)
p4 = Product("Sichqoncha", 25, 100)

products = [p1, p2, p3, p4]

max_product = max(products, key=lambda p: p.total_price())

print(f"\nEng qimmat inventar: {max_product.name}")
print(f"Umumiy qiymati: ${max_product.total_price()}")
