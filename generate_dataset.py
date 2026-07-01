from faker import Faker
import pandas as pd
import random

fake = Faker('en_IN')

cities = [
    "Delhi", "Mumbai", "Bangalore", "Kolkata",
    "Chennai", "Hyderabad", "Pune", "Lucknow",
    "Patna", "Jaipur"
]

states = {
    "Delhi": "Delhi",
    "Mumbai": "Maharashtra",
    "Bangalore": "Karnataka",
    "Kolkata": "West Bengal",
    "Chennai": "Tamil Nadu",
    "Hyderabad": "Telangana",
    "Pune": "Maharashtra",
    "Lucknow": "Uttar Pradesh",
    "Patna": "Bihar",
    "Jaipur": "Rajasthan"
}

channels = [
    "Instagram",
    "Google Ads",
    "Referral",
    "YouTube",
    "Facebook"
]

customers = []

for i in range(1, 10001):
    city = random.choice(cities)

    customers.append({
        "customer_id": f"C{i:05d}",
        "customer_name": fake.name(),
        "gender": random.choice(["Male", "Female"]),
        "age": random.randint(18, 60),
        "city": city,
        "state": states[city],
        "join_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        ),
        "acquisition_channel": random.choice(channels)
    })

df = pd.DataFrame(customers)

df.to_csv("customers.csv", index=False)

print("customers.csv created successfully!")

# ================= PRODUCTS DATASET =================

categories = {
    "Electronics": [
        "Smartphone", "Laptop", "Smart TV", "Headphones", "Smart Watch"
    ],
    "Fashion": [
        "T-Shirt", "Jeans", "Shoes", "Jacket", "Kurta"
    ],
    "Home & Kitchen": [
        "Mixer", "Cookware Set", "Water Bottle", "Vacuum Cleaner", "Air Fryer"
    ],
    "Beauty": [
        "Face Wash", "Shampoo", "Perfume", "Lipstick", "Body Lotion"
    ],
    "Books": [
        "Novel", "Python Book", "SQL Book", "Data Science Book", "Biography"
    ]
}

brands = [
    "Apple", "Samsung", "Nike", "Adidas", "Puma",
    "Philips", "Boat", "Mamaearth", "Penguin", "Prestige"
]

products = []

for i in range(1, 1001):

    category = random.choice(list(categories.keys()))
    product_name = random.choice(categories[category])
    brand = random.choice(brands)

    cost_price = random.randint(200, 5000)
    selling_price = cost_price + random.randint(100, 2000)

    products.append({
        "product_id": f"P{i:04d}",
        "product_name": product_name,
        "category": category,
        "brand": brand,
        "cost_price": cost_price,
        "selling_price": selling_price
    })

products_df = pd.DataFrame(products)

products_df.to_csv("products.csv", index=False)

print("products.csv created successfully!")


# ================= ORDERS DATASET =================

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "COD",
    "Wallet"
]

order_statuses = [
    "Delivered",
    "Cancelled",
    "Returned"
]

orders = []

for i in range(1, 50001):

    orders.append({

        "order_id": f"O{i:06d}",

        "customer_id": f"C{random.randint(1,10000):05d}",

        "order_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        ),

        "payment_method": random.choice(payment_methods),

        "coupon_used": random.choice(["Yes", "No"]),

        "delivery_days": random.randint(1,7),

        "order_status": random.choices(
            order_statuses,
            weights=[90,5,5]
        )[0]

    })

orders_df = pd.DataFrame(orders)

orders_df.to_csv("orders.csv", index=False)

print("orders.csv created successfully!")


# ================= ORDER ITEMS DATASET =================

order_items = []

for i in range(1, 100001):

    order_items.append({

        "order_item_id": f"OI{i:06d}",

        "order_id": f"O{random.randint(1,50000):06d}",

        "product_id": f"P{random.randint(1,1000):04d}",

        "quantity": random.randint(1,5),

        "discount_percentage": random.choice(
            [0, 5, 10, 15, 20, 25, 30]
        )

    })

order_items_df = pd.DataFrame(order_items)

order_items_df.to_csv(
    "order_items.csv",
    index=False
)

print("order_items.csv created successfully!")