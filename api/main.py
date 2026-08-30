from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from models import Customer, Product, Category, Supplier, Review, Inventory, Payment, Shipping, Coupon
from seed_data import seed_all
from schemas import StatsResponse, HealthResponse, SeedResponse
from routes import router

app = FastAPI(
    title="E-commerce Dirty Data API",
    description=(
        "API que simula una fuente de datos real de e-commerce con **datos sucios** para practicar procesos ETL.\n\n"
        "## Que contiene\n"
        "Esta API tiene **10 tablas** con problemas de calidad de datos tipicos de fuentes reales:\n"
        "- Nulos, strings vacios, espacios extra\n"
        "- Valores fuera de rango (precios negativos, ratings > 5)\n"
        "- Formatos inconsistentes (fechas, categorias, statuses)\n"
        "- IDs que referencian registros inexistentes (foreign keys rotas)\n"
        "- Registros duplicados exactos\n"
        "- Tags HTML en campos de texto\n"
        "- Strings donde deberian ser numeros (\"N/A\", \"unlimited\")\n\n"
        "## CRUD Completo\n"
        "Cada tabla tiene endpoints para **Crear, Leer, Actualizar y Eliminar**:\n"
        "- `GET /tabla` - Listar con paginacion\n"
        "- `GET /tabla/{id}` - Obtener uno por ID\n"
        "- `POST /tabla` - Crear uno nuevo\n"
        "- `PUT /tabla/{id}` - Actualizar completo\n"
        "- `PATCH /tabla/{id}` - Actualizar parcial\n"
        "- `DELETE /tabla/{id}` - Eliminar\n\n"
        "## Como usar\n"
        "1. Visita `/stats` para ver cuantos registros hay en cada tabla\n"
        "2. Usa los endpoints `GET` para explorar los datos sucios\n"
        "3. Usa `POST` para agregar datos nuevos\n"
        "4. Usa `PUT/PATCH` para modificar registros existentes\n"
        "5. Usa `DELETE` para eliminar registros\n"
        "6. Usa `POST /seed` para regenerar todos los datos desde cero\n\n"
        "## Tablas disponibles\n"
        "| Tabla | Registros | Descripcion |\n"
        "|---|---|---|\n"
        "| customers | ~215 | Clientes con emails/nombres rotos |\n"
        "| products | ~520 | Productos con precios \"N/A\", negativos |\n"
        "| categories | 20 | Categorias con inconsistencias de formato |\n"
        "| suppliers | ~80 | Proveedores con ratings invalidos |\n"
        "| reviews | ~3030 | Resenas con ratings fuera de rango |\n"
        "| inventory | ~800 | Inventario con stock negativo |\n"
        "| payments | ~4000 | Pagos con montos negativos |\n"
        "| shipping | ~3500 | Envios con tracking duplicado |\n"
        "| coupons | ~100 | Cupones con descuentos invalidos |"
    ),
    version="2.0.0",
    contact={"name": "Data Engineering Practice"},
    license_info={"name": "MIT"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    db = next(get_db())
    result = seed_all(db)
    print(result)


@app.get("/", tags=["General"], summary="Info basica de la API")
def root():
    return {
        "message": "E-commerce Dirty Data API v2",
        "docs": "/docs",
        "tables": 10,
        "endpoints": {
            "customers": "/customers (GET, POST, PUT, PATCH, DELETE)",
            "products": "/products (GET, POST, PUT, PATCH, DELETE)",
            "categories": "/categories (GET, POST, PUT, PATCH, DELETE)",
            "suppliers": "/suppliers (GET, POST, PUT, PATCH, DELETE)",
            "reviews": "/reviews (GET, POST, PUT, PATCH, DELETE)",
            "inventory": "/inventory (GET, POST, PUT, PATCH, DELETE)",
            "payments": "/payments (GET, POST, PUT, PATCH, DELETE)",
            "shipping": "/shipping (GET, POST, PUT, PATCH, DELETE)",
            "coupons": "/coupons (GET, POST, PUT, PATCH, DELETE)",
        },
    }


@app.get("/health", tags=["General"], summary="Health check", response_model=HealthResponse)
def health():
    return {"status": "ok"}


@app.get("/stats", tags=["General"], summary="Estadisticas de la base de datos", response_model=StatsResponse)
def get_stats(db: Session = Depends(get_db)):
    return {
        "customers": db.query(Customer).count(),
        "products": db.query(Product).count(),
        "categories": db.query(Category).count(),
        "suppliers": db.query(Supplier).count(),
        "reviews": db.query(Review).count(),
        "inventory": db.query(Inventory).count(),
        "payments": db.query(Payment).count(),
        "shipping": db.query(Shipping).count(),
        "coupons": db.query(Coupon).count(),
    }


@app.post("/seed", tags=["General"], summary="Regenerar todos los datos", response_model=SeedResponse)
def seed_database(db: Session = Depends(get_db)):
    return seed_all(db)
