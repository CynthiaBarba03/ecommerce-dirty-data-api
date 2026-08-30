from pydantic import BaseModel, Field
from typing import Optional, List


class StatsResponse(BaseModel):
    customers: int
    products: int
    categories: int
    suppliers: int
    reviews: int
    inventory: int
    payments: int
    shipping: int
    coupons: int


class HealthResponse(BaseModel):
    status: str = Field(..., example="ok")


class MessageResponse(BaseModel):
    message: str
    id: Optional[int] = None


class SeedResponse(BaseModel):
    message: str
    customers: Optional[int] = None
    products: Optional[int] = None
    categories: Optional[int] = None
    suppliers: Optional[int] = None
    reviews: Optional[int] = None
    inventory: Optional[int] = None
    payments: Optional[int] = None
    shipping: Optional[int] = None
    coupons: Optional[int] = None


# ──── CUSTOMERS ────

class CustomerCreate(BaseModel):
    name: Optional[str] = Field(None, example="John Smith", description="Nombre del cliente")
    email: Optional[str] = Field(None, example="john@gmail.com", description="Email del cliente")
    phone: Optional[str] = Field(None, example="+1-555-123-4567", description="Telefono")
    city: Optional[str] = Field(None, example="New York", description="Ciudad")
    country: Optional[str] = Field(None, example="USA", description="Pais")
    registration_date: Optional[str] = Field(None, example="2024-01-15", description="Fecha de registro (YYYY-MM-DD)")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Smith",
                "email": "john.smith@gmail.com",
                "phone": "+1-555-123-4567",
                "city": "New York",
                "country": "USA",
                "registration_date": "2024-01-15"
            }
        }


class CustomerUpdate(BaseModel):
    name: Optional[str] = Field(None, example="John Smith Actualizado")
    email: Optional[str] = Field(None, example="john.updated@gmail.com")
    phone: Optional[str] = Field(None, example="+1-555-999-0000")
    city: Optional[str] = Field(None, example="Los Angeles")
    country: Optional[str] = Field(None, example="USA")
    registration_date: Optional[str] = Field(None, example="2024-06-01")


class CustomerResponse(BaseModel):
    id: int
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    city: Optional[str]
    country: Optional[str]
    registration_date: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedCustomers(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[CustomerResponse] = Field(..., description="Lista de clientes")


# ──── PRODUCTS ────

class ProductCreate(BaseModel):
    name: Optional[str] = Field(None, example="Wireless Headphones")
    category: Optional[str] = Field(None, example="Electronics")
    price: Optional[str] = Field(None, example="29.99", description="Precio como string (puede ser 'N/A', negativo, etc.)")
    stock: Optional[str] = Field(None, example="150", description="Stock como string (puede ser 'unlimited', negativo, etc.)")
    brand: Optional[str] = Field(None, example="Samsung")
    description: Optional[str] = Field(None, example="Audifonos bluetooth de alta calidad")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Wireless Bluetooth Headphones",
                "category": "Electronics",
                "price": "29.99",
                "stock": "150",
                "brand": "Samsung",
                "description": "Audifonos bluetooth de alta calidad"
            }
        }


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, example="Wireless Headphones Pro")
    category: Optional[str] = Field(None, example="Electronics")
    price: Optional[str] = Field(None, example="39.99")
    stock: Optional[str] = Field(None, example="200")
    brand: Optional[str] = Field(None, example="Samsung")
    description: Optional[str] = Field(None, example="Descripcion actualizada")


class ProductResponse(BaseModel):
    id: int
    name: Optional[str]
    category: Optional[str]
    price: Optional[str]
    stock: Optional[str]
    brand: Optional[str]
    description: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedProducts(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[ProductResponse] = Field(..., description="Lista de productos")


# ──── CATEGORIES ────

class CategoryCreate(BaseModel):
    name: Optional[str] = Field(None, example="Electronics")
    parent_id: Optional[str] = Field(None, example="1", description="ID de la categoria padre")
    description: Optional[str] = Field(None, example="Telefonos, laptops, gadgets")
    is_active: Optional[str] = Field(None, example="true", description="Si la categoria esta activa")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Electronics",
                "parent_id": None,
                "description": "Telefonos, laptops, gadgets",
                "is_active": "true"
            }
        }


class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, example="Electronics Updated")
    parent_id: Optional[str] = Field(None, example="1")
    description: Optional[str] = Field(None, example="Descripcion actualizada")
    is_active: Optional[str] = Field(None, example="false")


class CategoryResponse(BaseModel):
    id: int
    name: Optional[str]
    parent_id: Optional[str]
    description: Optional[str]
    is_active: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedCategories(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[CategoryResponse] = Field(..., description="Lista de categorias")


# ──── SUPPLIERS ────

class SupplierCreate(BaseModel):
    name: Optional[str] = Field(None, example="TechCorp Inc")
    contact_name: Optional[str] = Field(None, example="John Smith")
    email: Optional[str] = Field(None, example="contact@techcorp.com")
    phone: Optional[str] = Field(None, example="+1-555-123-4567")
    country: Optional[str] = Field(None, example="USA")
    rating: Optional[str] = Field(None, example="4.5", description="Rating del proveedor")
    is_active: Optional[str] = Field(None, example="true")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "TechCorp Inc",
                "contact_name": "John Smith",
                "email": "contact@techcorp.com",
                "phone": "+1-555-123-4567",
                "country": "USA",
                "rating": "4.5",
                "is_active": "true"
            }
        }


class SupplierUpdate(BaseModel):
    name: Optional[str] = Field(None, example="TechCorp Updated")
    contact_name: Optional[str] = Field(None, example="Jane Doe")
    email: Optional[str] = Field(None, example="updated@techcorp.com")
    phone: Optional[str] = Field(None, example="+1-555-999-0000")
    country: Optional[str] = Field(None, example="Germany")
    rating: Optional[str] = Field(None, example="5")
    is_active: Optional[str] = Field(None, example="false")


class SupplierResponse(BaseModel):
    id: int
    name: Optional[str]
    contact_name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    country: Optional[str]
    rating: Optional[str]
    is_active: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedSuppliers(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[SupplierResponse] = Field(..., description="Lista de proveedores")


# ──── REVIEWS ────

class ReviewCreate(BaseModel):
    product_id: Optional[str] = Field(None, example="15")
    customer_id: Optional[str] = Field(None, example="42")
    rating: Optional[str] = Field(None, example="4", description="Calificacion del 1 al 5")
    title: Optional[str] = Field(None, example="Gran producto")
    comment: Optional[str] = Field(None, example="Muy buen producto, lo recomiendo")
    verified_purchase: Optional[str] = Field(None, example="true")

    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "15",
                "customer_id": "42",
                "rating": "4",
                "title": "Gran producto",
                "comment": "El producto llego bien y funciona perfecto",
                "verified_purchase": "true"
            }
        }


class ReviewUpdate(BaseModel):
    product_id: Optional[str] = Field(None, example="15")
    customer_id: Optional[str] = Field(None, example="42")
    rating: Optional[str] = Field(None, example="5")
    title: Optional[str] = Field(None, example="Titulo actualizado")
    comment: Optional[str] = Field(None, example="Comentario actualizado")
    verified_purchase: Optional[str] = Field(None, example="false")


class ReviewResponse(BaseModel):
    id: int
    product_id: Optional[str]
    customer_id: Optional[str]
    rating: Optional[str]
    title: Optional[str]
    comment: Optional[str]
    verified_purchase: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedReviews(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[ReviewResponse] = Field(..., description="Lista de resenas")


# ──── INVENTORY ────

class InventoryCreate(BaseModel):
    product_id: Optional[str] = Field(None, example="15")
    warehouse: Optional[str] = Field(None, example="Warehouse A - New York")
    quantity: Optional[str] = Field(None, example="100")
    reorder_point: Optional[str] = Field(None, example="20")
    last_restock: Optional[str] = Field(None, example="2024-06-01")
    status: Optional[str] = Field(None, example="in_stock")

    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "15",
                "warehouse": "Warehouse A - New York",
                "quantity": "100",
                "reorder_point": "20",
                "last_restock": "2024-06-01",
                "status": "in_stock"
            }
        }


class InventoryUpdate(BaseModel):
    product_id: Optional[str] = Field(None, example="15")
    warehouse: Optional[str] = Field(None, example="Warehouse B - LA")
    quantity: Optional[str] = Field(None, example="50")
    reorder_point: Optional[str] = Field(None, example="10")
    last_restock: Optional[str] = Field(None, example="2024-07-01")
    status: Optional[str] = Field(None, example="low_stock")


class InventoryResponse(BaseModel):
    id: int
    product_id: Optional[str]
    warehouse: Optional[str]
    quantity: Optional[str]
    reorder_point: Optional[str]
    last_restock: Optional[str]
    status: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedInventory(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[InventoryResponse] = Field(..., description="Lista de inventario")


# ──── PAYMENTS ────

class PaymentCreate(BaseModel):
    order_id: Optional[str] = Field(None, example="1234")
    amount: Optional[str] = Field(None, example="99.99")
    method: Optional[str] = Field(None, example="credit_card")
    status: Optional[str] = Field(None, example="completed")
    transaction_id: Optional[str] = Field(None, example="TXN-123456")
    paid_at: Optional[str] = Field(None, example="2024-06-15 14:30:00")

    class Config:
        json_schema_extra = {
            "example": {
                "order_id": "1234",
                "amount": "99.99",
                "method": "credit_card",
                "status": "completed",
                "transaction_id": "TXN-123456",
                "paid_at": "2024-06-15 14:30:00"
            }
        }


class PaymentUpdate(BaseModel):
    order_id: Optional[str] = Field(None, example="1234")
    amount: Optional[str] = Field(None, example="149.99")
    method: Optional[str] = Field(None, example="paypal")
    status: Optional[str] = Field(None, example="refunded")
    transaction_id: Optional[str] = Field(None, example="TXN-789012")
    paid_at: Optional[str] = Field(None, example="2024-07-01 10:00:00")


class PaymentResponse(BaseModel):
    id: int
    order_id: Optional[str]
    amount: Optional[str]
    method: Optional[str]
    status: Optional[str]
    transaction_id: Optional[str]
    paid_at: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedPayments(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[PaymentResponse] = Field(..., description="Lista de pagos")


# ──── SHIPPING ────

class ShippingCreate(BaseModel):
    order_id: Optional[str] = Field(None, example="1234")
    carrier: Optional[str] = Field(None, example="FedEx")
    tracking_number: Optional[str] = Field(None, example="FDX123456789")
    status: Optional[str] = Field(None, example="pending")
    estimated_delivery: Optional[str] = Field(None, example="2024-07-15")
    actual_delivery: Optional[str] = Field(None, example="2024-07-13")
    cost: Optional[str] = Field(None, example="12.99")

    class Config:
        json_schema_extra = {
            "example": {
                "order_id": "1234",
                "carrier": "FedEx",
                "tracking_number": "FDX123456789",
                "status": "shipped",
                "estimated_delivery": "2024-07-15",
                "actual_delivery": None,
                "cost": "12.99"
            }
        }


class ShippingUpdate(BaseModel):
    order_id: Optional[str] = Field(None, example="1234")
    carrier: Optional[str] = Field(None, example="UPS")
    tracking_number: Optional[str] = Field(None, example="UPS987654321")
    status: Optional[str] = Field(None, example="delivered")
    estimated_delivery: Optional[str] = Field(None, example="2024-07-15")
    actual_delivery: Optional[str] = Field(None, example="2024-07-13")
    cost: Optional[str] = Field(None, example="15.99")


class ShippingResponse(BaseModel):
    id: int
    order_id: Optional[str]
    carrier: Optional[str]
    tracking_number: Optional[str]
    status: Optional[str]
    estimated_delivery: Optional[str]
    actual_delivery: Optional[str]
    cost: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedShipping(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[ShippingResponse] = Field(..., description="Lista de envios")


# ──── COUPONS ────

class CouponCreate(BaseModel):
    code: Optional[str] = Field(None, example="SUMMER2024")
    discount_type: Optional[str] = Field(None, example="percentage", description="Tipo: percentage, fixed, etc.")
    discount_value: Optional[str] = Field(None, example="20", description="Valor del descuento")
    min_order: Optional[str] = Field(None, example="50", description="Pedido minimo")
    max_uses: Optional[str] = Field(None, example="100", description="Usos maximos")
    used_count: Optional[str] = Field(None, example="0", description="Usos actuales")
    expires_at: Optional[str] = Field(None, example="2024-12-31")
    is_active: Optional[str] = Field(None, example="true")

    class Config:
        json_schema_extra = {
            "example": {
                "code": "SUMMER2024",
                "discount_type": "percentage",
                "discount_value": "20",
                "min_order": "50",
                "max_uses": "100",
                "used_count": "0",
                "expires_at": "2024-12-31",
                "is_active": "true"
            }
        }


class CouponUpdate(BaseModel):
    code: Optional[str] = Field(None, example="WINTER2024")
    discount_type: Optional[str] = Field(None, example="fixed")
    discount_value: Optional[str] = Field(None, example="15")
    min_order: Optional[str] = Field(None, example="75")
    max_uses: Optional[str] = Field(None, example="200")
    used_count: Optional[str] = Field(None, example="10")
    expires_at: Optional[str] = Field(None, example="2025-03-31")
    is_active: Optional[str] = Field(None, example="false")


class CouponResponse(BaseModel):
    id: int
    code: Optional[str]
    discount_type: Optional[str]
    discount_value: Optional[str]
    min_order: Optional[str]
    max_uses: Optional[str]
    used_count: Optional[str]
    expires_at: Optional[str]
    is_active: Optional[str]
    created_at: Optional[str] = Field(None, description="Fecha y hora de creacion (UTC)")
    updated_at: Optional[str] = Field(None, description="Fecha y hora de ultima modificacion (UTC)")


class PaginatedCoupons(BaseModel):
    total: int = Field(..., description="Total de registros en la base de datos")
    returned: int = Field(..., description="Registros devueltos en esta respuesta")
    page: int = Field(..., description="Pagina actual (1-indexed)")
    pages: int = Field(..., description="Total de paginas")
    data: List[CouponResponse] = Field(..., description="Lista de cupones")
