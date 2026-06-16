import random

CATEGORY_IDS = {
    "electronics": 1,
    "clothing": 2,
    "food": 3,
    "books": 4,
    "home": 5,
    "mobile_accessories": 7,
    "computers": 8,
    "health": 9,
    "beauty": 10,
    "toys": 11,
    "office": 12,
    "sports": 13,
    "footwear": 14,
    "automotive": 16,
    "pet": 17,
    "kitchen": 18,
    "gardening": 19,
    "fitness": 20,
    "stationery": 21
}

PRODUCT_CATALOG = {
    "Gaming Laptop": (8, [20], (70000, 180000), (5, 50)),
    "Wireless Mouse": (1, [20, 6], (500, 5000), (50, 400)),
    "Bluetooth Speaker": (1, [6, 7], (1000, 12000), (30, 250)),
    "Protein Powder": (20, [25], (1500, 6000), (20, 200)),
    "Dog Food": (17, [14], (500, 4000), (50, 300)),
    "Running Shoes": (14, [23], (1200, 12000), (30, 250)),
    "Face Wash": (10, [18], (150, 1000), (100, 700)),
    "Notebook Pack": (21, [21], (100, 800), (300, 3000)),
    "Toy Car": (11, [24], (200, 2500), (50, 500)),
    "Office Chair": (12, [10], (3000, 20000), (10, 100)),
    "Smart Watch": (1, [6, 19], (1500, 25000), (20, 200)),
    "Power Bank": (7, [19], (800, 5000), (50, 500)),
    "Business Laptop": (8, [20], (45000, 150000), (5, 60)),
    "Study Table": (5, [5, 10], (3000, 25000), (10, 120)),
    "Non-Stick Pan": (18, [15], (500, 4000), (30, 300)),
    "Cricket Bat": (13, [11], (800, 8000), (20, 150)),
    "Shampoo": (10, [18], (150, 1500), (100, 800)),
    "Ball Pen Set": (21, [21], (20, 500), (500, 5000)),
    "Car Phone Holder": (16, [13], (300, 2000), (50, 400)),
    "Yoga Mat": (20, [16, 25], (500, 3000), (50, 500)),
}

VARIANTS = [
    "Pro", "Max", "Ultra", "X500", "Prime",
    "Elite", "Plus", "Smart", "Classic", "Lite"
]

catalog_items = list(PRODUCT_CATALOG.items())

with open("products_data.sql", "w") as file:
    for i in range(26, 101):
        base_name, details = random.choice(catalog_items)

        category_id, supplier_ids, price_range, stock_range = details

        variant = random.choice(VARIANTS)
        product_name = f"{base_name} {variant} {i}"

        supplier_id = random.choice(supplier_ids)
        price = round(random.uniform(price_range[0], price_range[1]), 2)
        stock_quantity = random.randint(stock_range[0], stock_range[1])

        sql = f"""
INSERT INTO products
(product_name, category_id, supplier_id, price, stock_quantity)
VALUES
('{product_name}', {category_id}, {supplier_id}, {price}, {stock_quantity});
"""
        file.write(sql)

print("products_data.sql generated successfully!")
