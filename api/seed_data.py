import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import Customer, Product, Category, Supplier, Review, Inventory, Payment, Shipping, Coupon


def random_ts(start_year=2022, end_year=2025) -> str:
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    rand_days = random.randint(0, delta.days)
    rand_secs = random.randint(0, 86399)
    dt = start + timedelta(days=rand_days, seconds=rand_secs)
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def random_updated_after(created: str) -> str:
    """Genera updated_at posterior a created. Robusto ante fechas sucias (None, '', bad-date, YYYY-MM-DD)."""
    dt = None
    if created:
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                dt = datetime.strptime(created, fmt)
                break
            except Exception:
                continue
    if dt is None:
        # fallback: fecha sucia -> generar timestamp aleatorio en vez de crashear el seed
        return random_ts()
    offset = timedelta(days=random.randint(0, 30), seconds=random.randint(0, 86399))
    updated = dt + offset
    if updated > datetime(2025, 12, 31):
        updated = datetime(2025, 12, 31)
    return updated.strftime("%Y-%m-%d %H:%M:%S")


def generate_dirty_customers(count=200):
    cities = [
        "New York", "new york", "NEW YORK", "Los Angeles", "los angeles",
        "Chicago", "chicago", "Houston", "Houston ", " Houston",
        "Miami", "Miami", "San Francisco", "", "Dallas",
        "Seattle", "seattle", "Boston", "Boston ", "Denver",
        None, "  Phoenix", "Phoenix  ", "Portland", "Austin",
    ]

    countries = [
        "USA", "usa", "Usa", "United States", "US", "U.S.A.",
        "Canada", "canada", "Mexico", "mexico", "", None,
        "  UK", "United Kingdom", "Germany", None,
    ]

    first_names = [
        "John", "john", "JOHN", "Jane", "jane", "  Mike", "Mike ",
        "Sarah", "sarah", "", None, "Emily", "emily", "EMILY",
        "Chris", "chris", "Anna", "anna", "  David", "David  ",
        "Maria", "", "   ", None, "Pedro", "Lucia", "Carlos",
        "a", "ab", "X", "123", "!@#", "Admin", "test", "null",
        "undefined", "N/A", "---", "???", "0", "-1",
    ]

    last_names = [
        "Smith", "smith", "SMITH", "Johnson", "johnson",
        "Williams", "Williams ", " Brown", "brown", "Davis",
        "Miller", "", None, "  Wilson", "Wilson  ",
        "Moore", "moore", "Taylor", "taylor", "Anderson",
        "Thomas", "", "123", "!@#", "null", "undefined",
    ]

    domains = [
        "gmail.com", "yahoo.com", "hotmail.com", "outlook.com",
        "email.com", "mail.com", "", "test", "noemail",
        "fake.com", "invalid", "@email", "123", "company",
    ]

    customers = []
    for i in range(1, count + 1):
        first = random.choice(first_names) or "user"
        last = random.choice(last_names) or "unknown"

        if random.random() < 0.1:
            name = f"  {first} {last}  "
        elif random.random() < 0.05:
            name = f"{first} {last} {last}"
        elif random.random() < 0.03:
            name = ""
        elif random.random() < 0.02:
            name = None
        else:
            name = f"{first} {last}"

        domain = random.choice(domains)
        if random.random() < 0.08:
            email = f"{first.lower()}{random.randint(1,99)}@"
        elif random.random() < 0.06:
            email = f"{first.lower()}.{last.lower()}"
        elif random.random() < 0.05:
            email = f"  {first.lower()}@{domain}  "
        elif random.random() < 0.04:
            email = ""
        elif random.random() < 0.03:
            email = None
        elif random.random() < 0.02:
            email = f"{first.lower()}@{domain}.com.{domain}"
        else:
            email = f"{first.lower()}.{last.lower()}{random.randint(1,99)}@{domain}"

        phone_formats = [
            f"+1{random.randint(2000000000,9999999999)}",
            f"({random.randint(200,999)}) {random.randint(100,999)}-{random.randint(1000,9999)}",
            f"{random.randint(200,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}",
            "", None, "abc123", "123", "+",
        ]
        phone = random.choice(phone_formats)

        base_date = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1800))
        if random.random() < 0.05:
            reg_date = "2030-12-31"
        elif random.random() < 0.04:
            reg_date = "not-a-date"
        elif random.random() < 0.03:
            reg_date = ""
        elif random.random() < 0.02:
            reg_date = None
        elif random.random() < 0.02:
            reg_date = "31/12/2023"
        else:
            reg_date = base_date.strftime("%Y-%m-%d")

        created = random_ts()
        customers.append(Customer(
            id=i, name=name, email=email, phone=phone,
            city=random.choice(cities), country=random.choice(countries),
            registration_date=reg_date,
            created_at=created, updated_at=random_updated_after(created),
        ))

    for _ in range(15):
        original = random.choice(customers[:100])
        created = random_ts()
        customers.append(Customer(
            id=len(customers) + 1, name=original.name, email=original.email,
            phone=original.phone, city=original.city, country=original.country,
            registration_date=original.registration_date,
            created_at=created, updated_at=random_updated_after(created),
        ))

    return customers


def generate_dirty_products(count=500):
    categories = [
        "Electronics", "electronics", "ELECTRONICS", "Electrónicos",
        "Clothing", "clothing", "Clothing ", "  Clothing",
        "Home & Garden", "Home & Garden", "home", "HOME",
        "Sports", "sports", "Sports ", "Sports & Outdoors",
        "Books", "books", "BOOKS", "",
        "Toys", "toys", "Toy", "Toys & Games",
        None, "Food", "Automotive", "Health",
    ]

    brands = [
        "Samsung", "samsung", "SAMSUNG", "Samsung ",
        " Apple", "Apple", "APPLE", "Apple  ",
        "Sony", "sony", "SONY", "",
        "Nike", "nike", "NIKE", "Nike ",
        " Adidas", "adidas", "Adidas", "ADIDAS",
        None, "LG", "Bose", "Canon",
        "  Dell", "Dell  ", "HP", "Lenovo",
    ]

    product_templates = [
        ("Wireless Bluetooth Headphones", 29.99, 150),
        ("Running Shoes Pro", 89.99, 200),
        ("Organic Green Tea", 12.99, 500),
        ("Smart Watch Series 5", 199.99, 75),
        ("Cotton T-Shirt Classic", 19.99, 300),
        ("Stainless Steel Water Bottle", 14.99, 400),
        ("Yoga Mat Premium", 34.99, 120),
        ("Wireless Mouse Ergonomic", 24.99, 250),
        ("Denim Jeans Slim Fit", 49.99, 180),
        ("LED Desk Lamp", 39.99, 90),
        ("Protein Powder Chocolate", 44.99, 350),
        ("USB-C Charging Cable 6ft", 9.99, 600),
        ("Winter Jacket Waterproof", 129.99, 60),
        ("Garden Tool Set 5pcs", 29.99, 150),
        ("Basketball Official Size", 24.99, 200),
    ]

    products = []
    for i in range(1, count + 1):
        template = random.choice(product_templates)
        base_name, base_price, base_stock = template

        if random.random() < 0.08:
            name = f"  {base_name}  "
        elif random.random() < 0.05:
            name = f"{base_name} {base_name}"
        elif random.random() < 0.04:
            name = ""
        elif random.random() < 0.03:
            name = None
        else:
            name = f"{base_name} v{random.randint(1,5)}"

        if random.random() < 0.06:
            price = f"-{base_price}"
        elif random.random() < 0.05:
            price = "0.0"
        elif random.random() < 0.04:
            price = str(base_price * 1000)
        elif random.random() < 0.03:
            price = "N/A"
        elif random.random() < 0.02:
            price = None
        else:
            price = str(round(base_price * random.uniform(0.5, 2.0), 2))

        if random.random() < 0.05:
            stock = str(-random.randint(1, 50))
        elif random.random() < 0.04:
            stock = None
        elif random.random() < 0.03:
            stock = "unlimited"
        elif random.random() < 0.02:
            stock = "0"
        else:
            stock = str(random.randint(0, base_stock))

        descriptions = [
            f"High quality {base_name.lower()} for everyday use",
            f"  {base_name} - Premium Edition  ",
            "", None,
            f"<p>HTML description for {base_name}</p>",
            f"Amazing product! Buy now!!! Best price guaranteed!!!",
            f"SKU-{random.randint(10000,99999)}",
        ]

        base_date = datetime(2022, 1, 1) + timedelta(days=random.randint(0, 900))
        if random.random() < 0.04:
            created_at = "2030-01-01"
        elif random.random() < 0.03:
            created_at = "invalid-date"
        elif random.random() < 0.03:
            created_at = ""
        elif random.random() < 0.02:
            created_at = None
        else:
            created_at = base_date.strftime("%Y-%m-%d %H:%M:%S")

        updated_at = random_updated_after(created_at)
        products.append(Product(
            id=i, name=name, category=random.choice(categories),
            price=price, stock=stock, brand=random.choice(brands),
            description=random.choice(descriptions), created_at=created_at,
            updated_at=updated_at,
        ))

    for _ in range(20):
        original = random.choice(products[:50])
        updated_at = random_updated_after(original.created_at)
        products.append(Product(
            id=len(products) + 1, name=original.name, category=original.category,
            price=original.price, stock=original.stock, brand=original.brand,
            description=original.description, created_at=original.created_at,
            updated_at=updated_at,
        ))

    return products


def generate_dirty_categories():
    cat_data = [
        (1, "Electronics", None, "Phones, laptops, gadgets", "true"),
        (2, "Clothing", None, "Shirts, pants, jackets", "true"),
        (3, "Home & Garden", None, "Furniture, tools, decor", "true"),
        (4, "Sports", None, "Equipment, apparel, shoes", "true"),
        (5, "Books", None, "Fiction, non-fiction, textbooks", "true"),
        (6, "Toys", None, "Kids toys, board games", "true"),
        (7, "Food & Beverages", None, "Snacks, drinks, organic", "true"),
        (8, "Health & Beauty", None, "Skincare, supplements", "true"),
        (9, "Automotive", None, "Car parts, accessories", "true"),
        (10, "  Fashion", None, "Trendy clothing items", "true"),
        (11, "electronics", "1", "Subcategory", "true"),
        (12, "SPORTS", None, "", "true"),
        (13, "Old Category", None, "Deprecated", "false"),
        (14, "", None, "Empty name", "true"),
        (15, None, None, "No name", "true"),
        (16, "Home", "3", "", ""),
        (17, "Furniture", "3", None, "true"),
        (18, "Outdoor", "4", "Outdoor gear", "yes"),
        (19, "  Kids  ", "6", "  For kids  ", "true"),
        (20, "Supplements", "8", "Health supplements", "0"),
    ]

    categories = []
    for cid, name, parent, desc, active in cat_data:
        base_date = datetime(2021, 1, 1) + timedelta(days=random.randint(0, 600))
        if random.random() < 0.05:
            created = "2030-01-01"
        elif random.random() < 0.03:
            created = "bad-date"
        elif random.random() < 0.03:
            created = None
        else:
            created = base_date.strftime("%Y-%m-%d")

        updated_at = random_updated_after(created)
        categories.append(Category(
            id=cid, name=name, parent_id=str(parent) if parent else None,
            description=desc, is_active=active, created_at=created,
            updated_at=updated_at,
        ))

    return categories


def generate_dirty_suppliers(count=80):
    company_names = [
        "TechCorp Inc", "techcorp", "TECHCORP", "TechCorp ",
        " Global Supplies", "Global Supplies", "GlobalSupplies",
        "MegaDistro", "megadistro", "", None,
        "  FastShip Co", "FastShip Co  ", "QuickSource",
        "PrimeGoods LLC", "primegoods", "PrimeGoods LLC.",
        "123 Supplies", "AlphaTrade", "BetaWholesale",
        "  ", "N/A", "Test Company", "DEFUNCT Inc",
    ]

    contact_names = [
        "John Smith", "john smith", "JOHN SMITH", "John  Smith",
        "Jane Doe", "jane doe", "", None, "  Mike Brown",
        "Sarah Wilson", "sarah wilson", "123", "Admin",
        "  Contact  ", "Robert Johnson", "robert johnson",
    ]

    countries = [
        "USA", "usa", "China", "china", "CHINA",
        "Germany", "germany", "Japan", "japan",
        "", None, "Mexico", "Canada", "UK",
        "  Taiwan", "Taiwan  ", "South Korea", "India",
    ]

    suppliers = []
    for i in range(1, count + 1):
        name = random.choice(company_names)
        contact = random.choice(contact_names)

        email_domains = ["supply.com", "trading.com", "wholesale.com", "corp.com", "inc.com"]
        if random.random() < 0.08:
            email = f"contact{i}@"
        elif random.random() < 0.06:
            email = f"info@{random.choice(email_domains)}"
        elif random.random() < 0.04:
            email = ""
        elif random.random() < 0.03:
            email = None
        else:
            email = f"contact{i}@{random.choice(email_domains)}"

        if random.random() < 0.05:
            phone = None
        elif random.random() < 0.04:
            phone = "abc"
        else:
            phone = f"+1-{random.randint(200,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}"

        ratings = ["5", "4.5", "4", "3.5", "3", "2", "1",
                    "0", "-1", "6", "10", "N/A", "", None, "five"]
        is_active_opts = ["true", "false", "TRUE", "FALSE", "yes", "no", "1", "0", "", None]

        base_date = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1200))
        if random.random() < 0.04:
            created = "bad-date"
        elif random.random() < 0.03:
            created = None
        else:
            created = base_date.strftime("%Y-%m-%d")

        updated_at = random_updated_after(created)
        suppliers.append(Supplier(
            id=i, name=name, contact_name=contact, email=email,
            phone=phone, country=random.choice(countries),
            rating=random.choice(ratings), is_active=random.choice(is_active_opts),
            created_at=created, updated_at=updated_at,
        ))

    return suppliers


def generate_dirty_reviews(customers, products, count=3000):
    review_titles = [
        "Great product!", "great product!", "GREAT PRODUCT!",
        "  Amazing  ", "Terrible", "terrible", "TERrible",
        "Not worth the money", "Worth every penny", "",
        None, "123", "Best ever", "Worst ever",
        "OK I guess", "Pretty good", "DO NOT BUY",
        "Buy this now!!!", "Meh", "It's fine",
        "Product review", "Title here", "No title",
    ]

    review_comments = [
        "I love this product, it works perfectly!",
        "This is garbage, broke after one day",
        "  Decent quality for the price  ",
        "",
        None,
        "10/10 would recommend to a friend",
        "Worst purchase I have ever made",
        "Its okay nothing special",
        "GREAT VALUE!!! BEST THING EVER BUY NOW!!!",
        "The product arrived damaged and customer service was unhelpful",
        "<p>HTML tags in review</p>",
        "Buy from my link: scam-site.com",
        "a",
        "Doesn't match description at all",
        "Shipping took forever but product is good",
        "Perfect gift for anyone",
        "Stopped working after 2 weeks",
        "Exceeded my expectations",
        "Fair price, decent product",
        "!!!???###",
    ]

    reviews = []
    for i in range(1, count + 1):
        customer = random.choice(customers)
        product = random.choice(products)

        if random.random() < 0.05:
            rating = "0"
        elif random.random() < 0.04:
            rating = "-1"
        elif random.random() < 0.03:
            rating = "6"
        elif random.random() < 0.03:
            rating = "10"
        elif random.random() < 0.03:
            rating = None
        elif random.random() < 0.02:
            rating = "N/A"
        elif random.random() < 0.02:
            rating = ""
        else:
            rating = str(random.randint(1, 5))

        if random.random() < 0.03:
            pid = str(random.randint(9000, 9999))
        elif random.random() < 0.02:
            pid = None
        else:
            pid = str(product.id)

        if random.random() < 0.03:
            cid = str(random.randint(9000, 9999))
        elif random.random() < 0.02:
            cid = None
        else:
            cid = str(customer.id)

        verified_opts = ["true", "false", "TRUE", "FALSE", "yes", "no", "1", "0", "", None]

        base_date = datetime(2023, 1, 1) + timedelta(days=random.randint(0, 500))
        if random.random() < 0.04:
            created = "2030-12-31"
        elif random.random() < 0.03:
            created = "bad-date"
        elif random.random() < 0.03:
            created = None
        else:
            created = base_date.strftime("%Y-%m-%d %H:%M:%S")

        updated_at = random_updated_after(created)
        reviews.append(Review(
            id=i, product_id=pid, customer_id=cid, rating=rating,
            title=random.choice(review_titles), comment=random.choice(review_comments),
            verified_purchase=random.choice(verified_opts), created_at=created,
            updated_at=updated_at,
        ))

    for _ in range(30):
        original = random.choice(reviews[:100])
        updated_at = random_updated_after(original.created_at)
        reviews.append(Review(
            id=len(reviews) + 1, product_id=original.product_id,
            customer_id=original.customer_id, rating=original.rating,
            title=original.title, comment=original.comment,
            verified_purchase=original.verified_purchase, created_at=original.created_at,
            updated_at=updated_at,
        ))

    return reviews


def generate_dirty_inventory(products, count=800):
    warehouses = [
        "Warehouse A - New York", "warehouse a", "WAREHOUSE A",
        "  Warehouse B - LA", "Warehouse B - LA ", "Warehouse C",
        "", None, "WH-Main", "wh-main", "WH-Secondary",
        "123 Storage", "Main Hub", "  Main Hub  ", "Distribution Center",
    ]

    statuses = [
        "in_stock", "In Stock", "IN_STOCK", "in stock",
        "low_stock", "Low Stock", "LOW_STOCK",
        "out_of_stock", "Out of Stock", "OUT_OF_STOCK",
        "discontinued", "Discontinued",
        "", None, "unknown", "pending", "N/A",
    ]

    inventory = []
    for i in range(1, count + 1):
        product = random.choice(products)

        if random.random() < 0.05:
            pid = str(random.randint(9000, 9999))
        elif random.random() < 0.03:
            pid = None
        else:
            pid = str(product.id)

        if random.random() < 0.04:
            qty = str(-random.randint(1, 100))
        elif random.random() < 0.03:
            qty = None
        elif random.random() < 0.02:
            qty = "unlimited"
        elif random.random() < 0.02:
            qty = "N/A"
        else:
            qty = str(random.randint(0, 500))

        if random.random() < 0.04:
            reorder = None
        elif random.random() < 0.03:
            reorder = "abc"
        else:
            reorder = str(random.randint(10, 100))

        base_date = datetime(2023, 1, 1) + timedelta(days=random.randint(0, 400))
        if random.random() < 0.04:
            restock = "2030-01-01"
        elif random.random() < 0.03:
            restock = "bad-date"
        elif random.random() < 0.03:
            restock = None
        else:
            restock = base_date.strftime("%Y-%m-%d")

        created = random_ts()
        inventory.append(Inventory(
            id=i, product_id=pid, warehouse=random.choice(warehouses),
            quantity=qty, reorder_point=reorder, last_restock=restock,
            status=random.choice(statuses),
            created_at=created, updated_at=random_updated_after(created),
        ))

    return inventory


def generate_dirty_payments(sources, count=4000):
    methods = [
        "credit_card", "Credit Card", "CREDIT CARD", "credit card",
        "debit_card", "Debit Card", "debit card",
        "paypal", "PayPal", "PAYPAL",
        "bank_transfer", "Bank Transfer", "bank transfer",
        "crypto", "Bitcoin", "bitcoin",
        "cash", "Cash", "CASH",
        "", None, "gift_card", "other", "wire", "venmo",
    ]

    statuses = [
        "completed", "Completed", "COMPLETED",
        "pending", "Pending", "PENDING",
        "failed", "Failed", "FAILED",
        "refunded", "Refunded", "REFUNDED",
        "cancelled", "Cancelled",
        "", None, "processing", "error", "chargeback",
    ]

    payments = []
    for i in range(1, count + 1):
        source = random.choice(sources)

        if random.random() < 0.04:
            oid = str(random.randint(9000, 9999))
        elif random.random() < 0.03:
            oid = None
        else:
            oid = str(source.id)

        if random.random() < 0.05:
            amount = str(-random.randint(10, 500))
        elif random.random() < 0.04:
            amount = "0"
        elif random.random() < 0.03:
            amount = None
        elif random.random() < 0.03:
            amount = "N/A"
        elif random.random() < 0.02:
            amount = "999999.99"
        else:
            amount = str(round(random.uniform(5, 500), 2))

        if random.random() < 0.03:
            txn_id = ""
        elif random.random() < 0.02:
            txn_id = None
        elif random.random() < 0.02:
            txn_id = "duplicate-txn-123"
        else:
            txn_id = f"TXN-{random.randint(100000, 999999)}"

        base_date = datetime(2023, 1, 1) + timedelta(days=random.randint(0, 400))
        if random.random() < 0.04:
            paid_at = "2030-12-31"
        elif random.random() < 0.03:
            paid_at = "bad-date"
        elif random.random() < 0.03:
            paid_at = None
        else:
            paid_at = base_date.strftime("%Y-%m-%d %H:%M:%S")

        created = random_ts()
        payments.append(Payment(
            id=i, order_id=oid, amount=amount, method=random.choice(methods),
            status=random.choice(statuses), transaction_id=txn_id, paid_at=paid_at,
            created_at=created, updated_at=random_updated_after(created),
        ))

    return payments


def generate_dirty_shipping(sources, count=3500):
    carriers = [
        "FedEx", "fedex", "FEDEX", "Fedex",
        "UPS", "ups", "Ups",
        "DHL", "dhl", "Dhl",
        "USPS", "usps", "Usps",
        "Amazon Logistics", "amazon logistics", "AMAZON",
        "", None, "Local Courier", "Self Pickup", "123",
    ]

    statuses = [
        "pending", "Pending", "PENDING",
        "shipped", "Shipped", "SHIPPED",
        "in_transit", "In Transit", "IN_TRANSIT",
        "delivered", "Delivered", "DELIVERED",
        "returned", "Returned", "RETURNED",
        "lost", "Lost", "LOST",
        "delayed", "Delayed",
        "", None, "unknown", "N/A",
    ]

    shipping = []
    for i in range(1, count + 1):
        source = random.choice(sources)

        if random.random() < 0.04:
            oid = str(random.randint(9000, 9999))
        elif random.random() < 0.03:
            oid = None
        else:
            oid = str(source.id)

        if random.random() < 0.06:
            tracking = ""
        elif random.random() < 0.04:
            tracking = None
        elif random.random() < 0.03:
            tracking = "123"
        elif random.random() < 0.02:
            tracking = f"DUPLICATE-{random.randint(100,999)}"
        else:
            tracking = f"{random.choice(['FDX','UPS','DHL','USPS'])}{random.randint(100000000,999999999)}"

        base_date = datetime(2023, 6, 1) + timedelta(days=random.randint(0, 300))
        if random.random() < 0.04:
            est = "2030-12-31"
        elif random.random() < 0.03:
            est = "bad-date"
        elif random.random() < 0.03:
            est = None
        else:
            est = base_date.strftime("%Y-%m-%d")

        if random.random() < 0.06:
            actual = None
        elif random.random() < 0.04:
            actual = "bad-date"
        elif random.random() < 0.03:
            actual = ""
        else:
            actual = (base_date + timedelta(days=random.randint(1, 10))).strftime("%Y-%m-%d")

        if random.random() < 0.04:
            cost = str(-random.randint(5, 50))
        elif random.random() < 0.03:
            cost = None
        elif random.random() < 0.02:
            cost = "free"
        elif random.random() < 0.02:
            cost = "N/A"
        else:
            cost = str(round(random.uniform(0, 50), 2))

        created = random_ts()
        shipping.append(Shipping(
            id=i, order_id=oid, carrier=random.choice(carriers),
            tracking_number=tracking, status=random.choice(statuses),
            estimated_delivery=est, actual_delivery=actual, cost=cost,
            created_at=created, updated_at=random_updated_after(created),
        ))

    return shipping


def generate_dirty_coupons(count=100):
    discount_types = [
        "percentage", "Percentage", "PERCENTAGE", "percent",
        "fixed", "Fixed", "FIXED", "dollar",
        "", None, "buy_one_get_one", "bogo", "free_shipping",
        "invalid_type", "123",
    ]

    coupons = []
    used_codes = set()
    for i in range(1, count + 1):
        if random.random() < 0.08:
            code = ""
        elif random.random() < 0.06:
            code = None
        elif random.random() < 0.04:
            code = "  SP2024  "
        elif random.random() < 0.03:
            code = "duplicate"
        else:
            code = f"{''.join(random.choices(string.ascii_uppercase, k=3))}{random.randint(10,99)}"

        if code and code.lower() in {c.lower() for c in used_codes} and code != "duplicate":
            code = f"{code}-{i}"
        if code:
            used_codes.add(code)

        if random.random() < 0.05:
            dval = "-10"
        elif random.random() < 0.04:
            dval = "0"
        elif random.random() < 0.04:
            dval = "200"
        elif random.random() < 0.03:
            dval = None
        elif random.random() < 0.03:
            dval = "N/A"
        else:
            dval = str(random.choice([5, 10, 15, 20, 25, 50]))

        if random.random() < 0.04:
            min_order = None
        elif random.random() < 0.03:
            min_order = "-50"
        else:
            min_order = str(random.choice([0, 10, 25, 50, 100]))

        if random.random() < 0.04:
            max_uses = None
        elif random.random() < 0.03:
            max_uses = "0"
        else:
            max_uses = str(random.choice([10, 50, 100, 500, 1000]))

        if random.random() < 0.04:
            used = None
        elif random.random() < 0.03:
            used = "-5"
        else:
            used = str(random.randint(0, 200))

        base_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))
        if random.random() < 0.04:
            expires = "2020-01-01"
        elif random.random() < 0.03:
            expires = "bad-date"
        elif random.random() < 0.03:
            expires = None
        else:
            expires = base_date.strftime("%Y-%m-%d")

        is_active_opts = ["true", "false", "TRUE", "FALSE", "yes", "no", "1", "0", "", None]

        created = random_ts()
        coupons.append(Coupon(
            id=i, code=code, discount_type=random.choice(discount_types),
            discount_value=dval, min_order=min_order, max_uses=max_uses,
            used_count=used, expires_at=expires, is_active=random.choice(is_active_opts),
            created_at=created, updated_at=random_updated_after(created),
        ))

    return coupons


def seed_all(db: Session):
    existing = db.query(Customer).count()
    if existing > 0:
        return {"message": f"Database already has {existing} customers. Skipping seed."}

    customers = generate_dirty_customers(200)
    products = generate_dirty_products(500)
    categories = generate_dirty_categories()
    suppliers = generate_dirty_suppliers(80)

    db.add_all(customers)
    db.add_all(products)
    db.add_all(categories)
    db.add_all(suppliers)
    db.commit()

    reviews = generate_dirty_reviews(customers, products, 3000)
    inventory = generate_dirty_inventory(products, 800)
    payments = generate_dirty_payments(customers, count=4000)
    shipping_list = generate_dirty_shipping(customers, count=3500)
    coupons = generate_dirty_coupons(100)

    db.add_all(reviews)
    db.add_all(inventory)
    db.add_all(payments)
    db.add_all(shipping_list)
    db.add_all(coupons)
    db.commit()

    return {
        "message": "Seed data created successfully",
        "customers": len(customers),
        "products": len(products),
        "categories": len(categories),
        "suppliers": len(suppliers),
        "reviews": len(reviews),
        "inventory": len(inventory),
        "payments": len(payments),
        "shipping": len(shipping_list),
        "coupons": len(coupons),
    }


def add_dirty_order(db: Session):
    last_order = db.query(Review).order_by(Review.id.desc()).first()
    new_id = (last_order.id if last_order else 0) + 1

    customers = db.query(Customer).all()
    products = db.query(Product).all()

    if not customers or not products:
        return None

    customer = random.choice(customers)
    product = random.choice(products)

    if random.random() < 0.5:
        created = random.choice([None, "", "bad-date", "2030-13-45"])
        review = Review(
            id=new_id,
            customer_id=random.choice([str(customer.id), None, "99999", "-1"]),
            product_id=random.choice([str(product.id), None, "99999"]),
            rating=random.choice(["0", "-1", "6", "10", None, "N/A", ""]),
            title=random.choice(["", None, "123", "Test review!!!"]),
            comment=random.choice(["", None, "<p>html</p>", "Buy my stuff!!! scam.com"]),
            verified_purchase=random.choice([None, "", "invalid"]),
            created_at=created, updated_at=random_updated_after(created) if created else random.choice([None, "", "bad-date"]),
        )
    else:
        created = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        review = Review(
            id=new_id,
            customer_id=str(customer.id),
            product_id=str(product.id),
            rating=str(random.randint(1, 5)),
            title="New review",
            comment="This is a new review added via API",
            verified_purchase="true",
            created_at=created, updated_at=random_updated_after(created),
        )

    db.add(review)
    db.commit()
    db.refresh(review)
    return {"message": f"Review {review.id} created", "review_id": review.id}
