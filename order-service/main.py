from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine, Base
from models import Order
from schemas import OrderCreate, OrderOut

app = FastAPI(title="Order Service")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/orders", response_model=OrderOut)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    o = Order(product=payload.product, quantity=payload.quantity)
    db.add(o)
    db.commit()
    db.refresh(o)
    return o

@app.get("/orders", response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db)):
    return db.execute(select(Order).order_by(Order.id.desc())).scalars().all()
