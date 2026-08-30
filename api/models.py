from sqlalchemy import Column, Integer, Text
from database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    name = Column(Text)
    email = Column(Text)
    phone = Column(Text)
    city = Column(Text)
    country = Column(Text)
    registration_date = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(Text)
    category = Column(Text)
    price = Column(Text)
    stock = Column(Text)
    brand = Column(Text)
    description = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(Text)
    parent_id = Column(Text)
    description = Column(Text)
    is_active = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True)
    name = Column(Text)
    contact_name = Column(Text)
    email = Column(Text)
    phone = Column(Text)
    country = Column(Text)
    rating = Column(Text)
    is_active = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)
    product_id = Column(Text)
    customer_id = Column(Text)
    rating = Column(Text)
    title = Column(Text)
    comment = Column(Text)
    verified_purchase = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True)
    product_id = Column(Text)
    warehouse = Column(Text)
    quantity = Column(Text)
    reorder_point = Column(Text)
    last_restock = Column(Text)
    status = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    order_id = Column(Text)
    amount = Column(Text)
    method = Column(Text)
    status = Column(Text)
    transaction_id = Column(Text)
    paid_at = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Shipping(Base):
    __tablename__ = "shipping"

    id = Column(Integer, primary_key=True)
    order_id = Column(Text)
    carrier = Column(Text)
    tracking_number = Column(Text)
    status = Column(Text)
    estimated_delivery = Column(Text)
    actual_delivery = Column(Text)
    cost = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True)
    code = Column(Text)
    discount_type = Column(Text)
    discount_value = Column(Text)
    min_order = Column(Text)
    max_uses = Column(Text)
    used_count = Column(Text)
    expires_at = Column(Text)
    is_active = Column(Text)
    created_at = Column(Text)
    updated_at = Column(Text)
