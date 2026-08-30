from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Type, TypeVar, Generic

from database import get_db
from models import Customer, Product, Category, Supplier, Review, Inventory, Payment, Shipping, Coupon
from schemas import (
    CustomerCreate, CustomerUpdate, CustomerResponse,
    ProductCreate, ProductUpdate, ProductResponse,
    CategoryCreate, CategoryUpdate, CategoryResponse,
    SupplierCreate, SupplierUpdate, SupplierResponse,
    ReviewCreate, ReviewUpdate, ReviewResponse,
    InventoryCreate, InventoryUpdate, InventoryResponse,
    PaymentCreate, PaymentUpdate, PaymentResponse,
    ShippingCreate, ShippingUpdate, ShippingResponse,
    CouponCreate, CouponUpdate, CouponResponse,
    MessageResponse,
)

router = APIRouter()

T = TypeVar("T")


def get_next_id(db: Session, model) -> int:
    last = db.query(model).order_by(model.id.desc()).first()
    return (last.id if last else 0) + 1


def paginate(db: Session, model, skip: int, limit: int):
    items = db.query(model).offset(skip).limit(limit).all()
    total = db.query(model).count()
    return {
        "total": total,
        "returned": len(items),
        "page": (skip // limit) + 1,
        "pages": (total + limit - 1) // limit,
        "data": items,
    }


# ═══════════════════════════════════════════
#  CUSTOMERS
# ═══════════════════════════════════════════

@router.get(
    "/customers",
    tags=["Clientes"],
    summary="Listar clientes",
    description="Obtiene una lista paginada de clientes con datos sucios. Problemas tipicos: nombres con espacios extra, emails incompletos, ciudades con formatos inconsistentes.",
    response_model=None,
)
def list_customers(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Customer, skip, limit)


@router.get(
    "/customers/{customer_id}",
    tags=["Clientes"],
    summary="Obtener un cliente por ID",
    description="Devuelve un cliente especifico por su ID. Retorna 404 si no existe.",
    response_model=CustomerResponse,
    responses={404: {"description": "Cliente no encontrado"}},
)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    item = db.query(Customer).filter(Customer.id == customer_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
    return item


@router.post(
    "/customers",
    tags=["Clientes"],
    summary="Crear un cliente nuevo",
    description="Crea un cliente nuevo. Todos los campos son opcionales para permitir datos sucios (nulos, vacios, etc.).",
    response_model=CustomerResponse,
    status_code=201,
    responses={201: {"description": "Cliente creado exitosamente"}},
)
def create_customer(body: CustomerCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Customer)
    item = Customer(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/customers/{customer_id}",
    tags=["Clientes"],
    summary="Actualizar un cliente completo",
    description="Actualiza todos los campos de un cliente. Los campos no enviados se establecen como null.",
    response_model=CustomerResponse,
    responses={404: {"description": "Cliente no encontrado"}},
)
def update_customer(customer_id: int, body: CustomerCreate, db: Session = Depends(get_db)):
    item = db.query(Customer).filter(Customer.id == customer_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/customers/{customer_id}",
    tags=["Clientes"],
    summary="Actualizar parcialmente un cliente",
    description="Actualiza solo los campos enviados. Los campos omitidos no se modifican.",
    response_model=CustomerResponse,
    responses={404: {"description": "Cliente no encontrado"}},
)
def patch_customer(customer_id: int, body: CustomerUpdate, db: Session = Depends(get_db)):
    item = db.query(Customer).filter(Customer.id == customer_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/customers/{customer_id}",
    tags=["Clientes"],
    summary="Eliminar un cliente",
    description="Elimina un cliente permanentemente de la base de datos.",
    response_model=MessageResponse,
    responses={404: {"description": "Cliente no encontrado"}},
)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    item = db.query(Customer).filter(Customer.id == customer_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Customer {customer_id} deleted"}


# ═══════════════════════════════════════════
#  PRODUCTS
# ═══════════════════════════════════════════

@router.get(
    "/products",
    tags=["Productos"],
    summary="Listar productos",
    description="Lista paginada de productos. Problemas: precios 'N/A', negativos, stock 'unlimited', HTML en descripciones.",
    response_model=None,
)
def list_products(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Product, skip, limit)


@router.get(
    "/products/{product_id}",
    tags=["Productos"],
    summary="Obtener un producto por ID",
    response_model=ProductResponse,
    responses={404: {"description": "Producto no encontrado"}},
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    item = db.query(Product).filter(Product.id == product_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    return item


@router.post(
    "/products",
    tags=["Productos"],
    summary="Crear un producto nuevo",
    description="Crea un producto nuevo. Los campos 'price' y 'stock' son strings para permitir valores sucios.",
    response_model=ProductResponse,
    status_code=201,
)
def create_product(body: ProductCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Product)
    item = Product(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/products/{product_id}",
    tags=["Productos"],
    summary="Actualizar un producto completo",
    response_model=ProductResponse,
    responses={404: {"description": "Producto no encontrado"}},
)
def update_product(product_id: int, body: ProductCreate, db: Session = Depends(get_db)):
    item = db.query(Product).filter(Product.id == product_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/products/{product_id}",
    tags=["Productos"],
    summary="Actualizar parcialmente un producto",
    response_model=ProductResponse,
    responses={404: {"description": "Producto no encontrado"}},
)
def patch_product(product_id: int, body: ProductUpdate, db: Session = Depends(get_db)):
    item = db.query(Product).filter(Product.id == product_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/products/{product_id}",
    tags=["Productos"],
    summary="Eliminar un producto",
    response_model=MessageResponse,
    responses={404: {"description": "Producto no encontrado"}},
)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    item = db.query(Product).filter(Product.id == product_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Product {product_id} deleted"}


# ═══════════════════════════════════════════
#  CATEGORIES
# ═══════════════════════════════════════════

@router.get(
    "/categories",
    tags=["Categorias"],
    summary="Listar categorias",
    description="Lista de categorias. Problemas: nombres inconsistentes, parent_id rotos, is_active con valores mixtos.",
    response_model=None,
)
def list_categories(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Category, skip, limit)


@router.get(
    "/categories/{category_id}",
    tags=["Categorias"],
    summary="Obtener una categoria por ID",
    response_model=CategoryResponse,
    responses={404: {"description": "Categoria no encontrada"}},
)
def get_category(category_id: int, db: Session = Depends(get_db)):
    item = db.query(Category).filter(Category.id == category_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    return item


@router.post(
    "/categories",
    tags=["Categorias"],
    summary="Crear una categoria nueva",
    response_model=CategoryResponse,
    status_code=201,
)
def create_category(body: CategoryCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Category)
    item = Category(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/categories/{category_id}",
    tags=["Categorias"],
    summary="Actualizar una categoria completa",
    response_model=CategoryResponse,
    responses={404: {"description": "Categoria no encontrada"}},
)
def update_category(category_id: int, body: CategoryCreate, db: Session = Depends(get_db)):
    item = db.query(Category).filter(Category.id == category_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/categories/{category_id}",
    tags=["Categorias"],
    summary="Actualizar parcialmente una categoria",
    response_model=CategoryResponse,
    responses={404: {"description": "Categoria no encontrada"}},
)
def patch_category(category_id: int, body: CategoryUpdate, db: Session = Depends(get_db)):
    item = db.query(Category).filter(Category.id == category_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/categories/{category_id}",
    tags=["Categorias"],
    summary="Eliminar una categoria",
    response_model=MessageResponse,
    responses={404: {"description": "Categoria no encontrada"}},
)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    item = db.query(Category).filter(Category.id == category_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Category {category_id} deleted"}


# ═══════════════════════════════════════════
#  SUPPLIERS
# ═══════════════════════════════════════════

@router.get(
    "/suppliers",
    tags=["Proveedores"],
    summary="Listar proveedores",
    description="Lista de proveedores. Problemas: ratings fuera de rango, emails invalidos, nombres inconsistentes.",
    response_model=None,
)
def list_suppliers(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Supplier, skip, limit)


@router.get(
    "/suppliers/{supplier_id}",
    tags=["Proveedores"],
    summary="Obtener un proveedor por ID",
    response_model=SupplierResponse,
    responses={404: {"description": "Proveedor no encontrado"}},
)
def get_supplier(supplier_id: int, db: Session = Depends(get_db)):
    item = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Supplier {supplier_id} not found")
    return item


@router.post(
    "/suppliers",
    tags=["Proveedores"],
    summary="Crear un proveedor nuevo",
    response_model=SupplierResponse,
    status_code=201,
)
def create_supplier(body: SupplierCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Supplier)
    item = Supplier(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/suppliers/{supplier_id}",
    tags=["Proveedores"],
    summary="Actualizar un proveedor completo",
    response_model=SupplierResponse,
    responses={404: {"description": "Proveedor no encontrado"}},
)
def update_supplier(supplier_id: int, body: SupplierCreate, db: Session = Depends(get_db)):
    item = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Supplier {supplier_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/suppliers/{supplier_id}",
    tags=["Proveedores"],
    summary="Actualizar parcialmente un proveedor",
    response_model=SupplierResponse,
    responses={404: {"description": "Proveedor no encontrado"}},
)
def patch_supplier(supplier_id: int, body: SupplierUpdate, db: Session = Depends(get_db)):
    item = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Supplier {supplier_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/suppliers/{supplier_id}",
    tags=["Proveedores"],
    summary="Eliminar un proveedor",
    response_model=MessageResponse,
    responses={404: {"description": "Proveedor no encontrado"}},
)
def delete_supplier(supplier_id: int, db: Session = Depends(get_db)):
    item = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Supplier {supplier_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Supplier {supplier_id} deleted"}


# ═══════════════════════════════════════════
#  REVIEWS
# ═══════════════════════════════════════════

@router.get(
    "/reviews",
    tags=["Resenas"],
    summary="Listar resenas",
    description="Lista de resenas. Problemas: ratings fuera de rango, HTML en comentarios, spam, foreign keys rotas.",
    response_model=None,
)
def list_reviews(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Review, skip, limit)


@router.get(
    "/reviews/{review_id}",
    tags=["Resenas"],
    summary="Obtener una resena por ID",
    response_model=ReviewResponse,
    responses={404: {"description": "Resena no encontrada"}},
)
def get_review(review_id: int, db: Session = Depends(get_db)):
    item = db.query(Review).filter(Review.id == review_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Review {review_id} not found")
    return item


@router.post(
    "/reviews",
    tags=["Resenas"],
    summary="Crear una resena nueva",
    description="Crea una resena. 50% de probabilidad de que sea sucia automaticamente si no envias datos.",
    response_model=ReviewResponse,
    status_code=201,
)
def create_review(body: ReviewCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Review)
    item = Review(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/reviews/{review_id}",
    tags=["Resenas"],
    summary="Actualizar una resena completa",
    response_model=ReviewResponse,
    responses={404: {"description": "Resena no encontrada"}},
)
def update_review(review_id: int, body: ReviewCreate, db: Session = Depends(get_db)):
    item = db.query(Review).filter(Review.id == review_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Review {review_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/reviews/{review_id}",
    tags=["Resenas"],
    summary="Actualizar parcialmente una resena",
    response_model=ReviewResponse,
    responses={404: {"description": "Resena no encontrada"}},
)
def patch_review(review_id: int, body: ReviewUpdate, db: Session = Depends(get_db)):
    item = db.query(Review).filter(Review.id == review_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Review {review_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/reviews/{review_id}",
    tags=["Resenas"],
    summary="Eliminar una resena",
    response_model=MessageResponse,
    responses={404: {"description": "Resena no encontrada"}},
)
def delete_review(review_id: int, db: Session = Depends(get_db)):
    item = db.query(Review).filter(Review.id == review_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Review {review_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Review {review_id} deleted"}


# ═══════════════════════════════════════════
#  INVENTORY
# ═══════════════════════════════════════════

@router.get(
    "/inventory",
    tags=["Inventario"],
    summary="Listar inventario",
    description="Lista de inventario. Problemas: cantidad negativa, 'unlimited', almacenes inconsistentes.",
    response_model=None,
)
def list_inventory(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Inventory, skip, limit)


@router.get(
    "/inventory/{inventory_id}",
    tags=["Inventario"],
    summary="Obtener un registro de inventario por ID",
    response_model=InventoryResponse,
    responses={404: {"description": "Registro no encontrado"}},
)
def get_inventory(inventory_id: int, db: Session = Depends(get_db)):
    item = db.query(Inventory).filter(Inventory.id == inventory_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Inventory {inventory_id} not found")
    return item


@router.post(
    "/inventory",
    tags=["Inventario"],
    summary="Crear un registro de inventario nuevo",
    response_model=InventoryResponse,
    status_code=201,
)
def create_inventory(body: InventoryCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Inventory)
    item = Inventory(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/inventory/{inventory_id}",
    tags=["Inventario"],
    summary="Actualizar un registro de inventario completo",
    response_model=InventoryResponse,
    responses={404: {"description": "Registro no encontrado"}},
)
def update_inventory(inventory_id: int, body: InventoryCreate, db: Session = Depends(get_db)):
    item = db.query(Inventory).filter(Inventory.id == inventory_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Inventory {inventory_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/inventory/{inventory_id}",
    tags=["Inventario"],
    summary="Actualizar parcialmente un registro de inventario",
    response_model=InventoryResponse,
    responses={404: {"description": "Registro no encontrado"}},
)
def patch_inventory(inventory_id: int, body: InventoryUpdate, db: Session = Depends(get_db)):
    item = db.query(Inventory).filter(Inventory.id == inventory_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Inventory {inventory_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/inventory/{inventory_id}",
    tags=["Inventario"],
    summary="Eliminar un registro de inventario",
    response_model=MessageResponse,
    responses={404: {"description": "Registro no encontrado"}},
)
def delete_inventory(inventory_id: int, db: Session = Depends(get_db)):
    item = db.query(Inventory).filter(Inventory.id == inventory_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Inventory {inventory_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Inventory {inventory_id} deleted"}


# ═══════════════════════════════════════════
#  PAYMENTS
# ═══════════════════════════════════════════

@router.get(
    "/payments",
    tags=["Pagos"],
    summary="Listar pagos",
    description="Lista de pagos. Problemas: montos negativos, metodos inconsistentes, transaction_id duplicado.",
    response_model=None,
)
def list_payments(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Payment, skip, limit)


@router.get(
    "/payments/{payment_id}",
    tags=["Pagos"],
    summary="Obtener un pago por ID",
    response_model=PaymentResponse,
    responses={404: {"description": "Pago no encontrado"}},
)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    item = db.query(Payment).filter(Payment.id == payment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    return item


@router.post(
    "/payments",
    tags=["Pagos"],
    summary="Crear un pago nuevo",
    response_model=PaymentResponse,
    status_code=201,
)
def create_payment(body: PaymentCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Payment)
    item = Payment(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/payments/{payment_id}",
    tags=["Pagos"],
    summary="Actualizar un pago completo",
    response_model=PaymentResponse,
    responses={404: {"description": "Pago no encontrado"}},
)
def update_payment(payment_id: int, body: PaymentCreate, db: Session = Depends(get_db)):
    item = db.query(Payment).filter(Payment.id == payment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/payments/{payment_id}",
    tags=["Pagos"],
    summary="Actualizar parcialmente un pago",
    response_model=PaymentResponse,
    responses={404: {"description": "Pago no encontrado"}},
)
def patch_payment(payment_id: int, body: PaymentUpdate, db: Session = Depends(get_db)):
    item = db.query(Payment).filter(Payment.id == payment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/payments/{payment_id}",
    tags=["Pagos"],
    summary="Eliminar un pago",
    response_model=MessageResponse,
    responses={404: {"description": "Pago no encontrado"}},
)
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    item = db.query(Payment).filter(Payment.id == payment_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Payment {payment_id} deleted"}


# ═══════════════════════════════════════════
#  SHIPPING
# ═══════════════════════════════════════════

@router.get(
    "/shipping",
    tags=["Envios"],
    summary="Listar envios",
    description="Lista de envios. Problemas: costos negativos, tracking duplicado, transportistas inconsistentes.",
    response_model=None,
)
def list_shipping(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Shipping, skip, limit)


@router.get(
    "/shipping/{shipping_id}",
    tags=["Envios"],
    summary="Obtener un envio por ID",
    response_model=ShippingResponse,
    responses={404: {"description": "Envio no encontrado"}},
)
def get_shipping(shipping_id: int, db: Session = Depends(get_db)):
    item = db.query(Shipping).filter(Shipping.id == shipping_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Shipping {shipping_id} not found")
    return item


@router.post(
    "/shipping",
    tags=["Envios"],
    summary="Crear un envio nuevo",
    response_model=ShippingResponse,
    status_code=201,
)
def create_shipping(body: ShippingCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Shipping)
    item = Shipping(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/shipping/{shipping_id}",
    tags=["Envios"],
    summary="Actualizar un envio completo",
    response_model=ShippingResponse,
    responses={404: {"description": "Envio no encontrado"}},
)
def update_shipping(shipping_id: int, body: ShippingCreate, db: Session = Depends(get_db)):
    item = db.query(Shipping).filter(Shipping.id == shipping_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Shipping {shipping_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/shipping/{shipping_id}",
    tags=["Envios"],
    summary="Actualizar parcialmente un envio",
    response_model=ShippingResponse,
    responses={404: {"description": "Envio no encontrado"}},
)
def patch_shipping(shipping_id: int, body: ShippingUpdate, db: Session = Depends(get_db)):
    item = db.query(Shipping).filter(Shipping.id == shipping_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Shipping {shipping_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/shipping/{shipping_id}",
    tags=["Envios"],
    summary="Eliminar un envio",
    response_model=MessageResponse,
    responses={404: {"description": "Envio no encontrado"}},
)
def delete_shipping(shipping_id: int, db: Session = Depends(get_db)):
    item = db.query(Shipping).filter(Shipping.id == shipping_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Shipping {shipping_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Shipping {shipping_id} deleted"}


# ═══════════════════════════════════════════
#  COUPONS
# ═══════════════════════════════════════════

@router.get(
    "/coupons",
    tags=["Cupones"],
    summary="Listar cupones",
    description="Lista de cupones. Problemas: codigos vacios, descuentos negativos, fechas expiradas.",
    response_model=None,
)
def list_coupons(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return paginate(db, Coupon, skip, limit)


@router.get(
    "/coupons/{coupon_id}",
    tags=["Cupones"],
    summary="Obtener un cupon por ID",
    response_model=CouponResponse,
    responses={404: {"description": "Cupon no encontrado"}},
)
def get_coupon(coupon_id: int, db: Session = Depends(get_db)):
    item = db.query(Coupon).filter(Coupon.id == coupon_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Coupon {coupon_id} not found")
    return item


@router.post(
    "/coupons",
    tags=["Cupones"],
    summary="Crear un cupon nuevo",
    response_model=CouponResponse,
    status_code=201,
)
def create_coupon(body: CouponCreate, db: Session = Depends(get_db)):
    new_id = get_next_id(db, Coupon)
    item = Coupon(id=new_id, **body.model_dump(exclude_unset=True))
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put(
    "/coupons/{coupon_id}",
    tags=["Cupones"],
    summary="Actualizar un cupon completo",
    response_model=CouponResponse,
    responses={404: {"description": "Cupon no encontrado"}},
)
def update_coupon(coupon_id: int, body: CouponCreate, db: Session = Depends(get_db)):
    item = db.query(Coupon).filter(Coupon.id == coupon_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Coupon {coupon_id} not found")
    for key, value in body.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch(
    "/coupons/{coupon_id}",
    tags=["Cupones"],
    summary="Actualizar parcialmente un cupon",
    response_model=CouponResponse,
    responses={404: {"description": "Cupon no encontrado"}},
)
def patch_coupon(coupon_id: int, body: CouponUpdate, db: Session = Depends(get_db)):
    item = db.query(Coupon).filter(Coupon.id == coupon_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Coupon {coupon_id} not found")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete(
    "/coupons/{coupon_id}",
    tags=["Cupones"],
    summary="Eliminar un cupon",
    response_model=MessageResponse,
    responses={404: {"description": "Cupon no encontrado"}},
)
def delete_coupon(coupon_id: int, db: Session = Depends(get_db)):
    item = db.query(Coupon).filter(Coupon.id == coupon_id).first()
    if not item:
        raise HTTPException(status_code=404, detail=f"Coupon {coupon_id} not found")
    db.delete(item)
    db.commit()
    return {"message": f"Coupon {coupon_id} deleted"}
