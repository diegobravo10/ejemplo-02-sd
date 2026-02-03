from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine, Base
from models import Product
from schemas import ProductCreate, ProductOut

app = FastAPI(title="Product Service")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # para práctica / examen
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Crea tablas al iniciar (ok para práctica)
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/products", response_model=ProductOut)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    existing = db.execute(select(Product).where(Product.name == payload.name)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=409, detail="El producto ya existe")

    p = Product(name=payload.name, price=payload.price)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@app.get("/products", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    return db.execute(select(Product).order_by(Product.id.desc())).scalars().all()
