class Product:
    CATEGORIES_TO_INCLUDE = {"drugs", "cosmetics", "vitamins", "sports nutrition"}
  
    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
    @property
    def name (self):
        return self._name
      
    @name.setter
    def name (self, value):
        if not isinstance (value, str) or not value.strip():
            raise ValueError("Inappropriate name. It cannot be empty.")
        self._name = value.strip()
    @property
    def price (self):
        return self._price

    @price.setter
    def price (self, value):
        if not isinstance (value,(int,float)) or value < 0:
            raise ValueError("Inappropriate price")
        self._price = value
      
    @property
    def quantity(self):
        return self._quantity
          
    @quantity.setter
    def quantity(self, value):
         if not isinstance (value,int) or value < 0:
             raise ValueError("Inappropriate quantity")
         self._quantity = value
    @property
    def category (self):
        return self._category
          
    @category.setter
    def category (self, value):
         if not isinstance (value, str) or value.lower() not in self.CATEGORIES_TO_INCLUDE:
            raise ValueError(f"Category must be one of: {', '.join(sorted(self.CATEGORIES_TO_INCLUDE))}")
         self._category = value.lower()

    def increase_stock(self, amount):
        if amount <= 0:
          raise ValueError("Amount must be greater than zero")
        self.quantity = self.quantity + amount
      
    def decrease_stock(self, amount):
        if amount <= 0:
            raise ValueError ("Amount must be greater than zero")
        if amount > self.quantity:
            raise ValueError (f"Not enough stock. Available: {self.quantity}")
        self.quantity = self.quantity - amount

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return (f"{self.name} | Category: {self.category} | "
                f"Price: {self.price:.2f} | In stock: {self.quantity}")
                
    def __eq__(self, other):
        if not isinstance (other, Product):
            return NotImplemented
        return self.name == other.name and self.category == other.category 

    def __lt__ (self, other): 
        if not isinstance (other, Product):
            return NotImplemented
        return self.price < other.price 
      
    def __add__ (self, other):
        if not isinstance (other, Product):
            return NotImplemented
        if self != other:
            raise ValueError ("You cannot add different products")
        return Product (self.name, self.price, self.quantity + other.quantity, self.category)

    def __mul__ (self, number):
        if not isinstance (number, int):
            return NotImplemented
        return Product(self.name, self.price, self.quantity * number, self.category) 
          
p1 = Product("Aspirin", 50, 100, "drugs")
p2 = Product("Aspirin", 50, 40, "drugs")
p3 = Product("Vitamin C", 120, 30, "vitamins")

print(p1)
print("Total value:", p1.calculate_total_value())

p1.increase_stock(20)
print("After increase:", p1.quantity)

p1.decrease_stock(10)
print("After decrease:", p1.quantity)

print("p1 == p2:", p1 == p2)
print("p1 < p3:", p1 < p3)
print(p1 + p2)
print(p1 * 2)



try:
    Product("", 10, 1, "drugs")
except ValueError as e:
    print("Error:", e)

try:
    p1.decrease_stock(10000)
except ValueError as e:
    print("Error:", e)

try:
    p1 + p3
except ValueError as e:
    print("Error:", e)     
   

  


