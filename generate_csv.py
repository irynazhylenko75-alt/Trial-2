import csv
import random
products = {
    "iPhone": ("Smartphones", 37999.00),
    "iPhone Pro": ("Smartphones", 51999.00),
    "iPad": ("Tablets", 16499.00),
    "iPad Air": ("Tablets", 27999.00),
    "MacBook Air": ("Laptops", 47999.00),
    "MacBook Pro": ("Laptops", 74999.00),
    "iMac": ("Desktops", 61999.00),
    "Mac mini": ("Desktops", 28999.00),
    "Apple Watch": ("Wearables", 18999.00),
    "AirPods": ("Accessories", 6299.00),
    "AirPods Pro": ("Accessories", 11499.00),
    "Apple Pencil": ("Accessories", 4699.00),
    "Magic Keyboard": ("Accessories", 4799.00),
    "AirTag": ("Accessories", 1399.00),
    "HomePod mini": ("Home", 4599.00),
}
statuses = ["completed","cancelled", "pending"]

with open("data/sales.csv", "w", encoding="utf-8") as f:
    f.write("id,product,category,quantity,price,status\n")
    for i in range(1,181):
        name = random.choice(list(products))
        category, price = products[name]
        quantity = random.randint(1,5)
        status = random.choice(statuses)
        f.write(f"{i},{name},{category},{quantity},{price:.2f},{status}\n")

    f.write("181,MacBook Pro,Laptops,-7,74999.00,completed\n")
    f.write("182,iPad,Tablets,1,abc,completed\n")
    f.write("183,AirPods,Accessories,3,6299.00,unknown\n")