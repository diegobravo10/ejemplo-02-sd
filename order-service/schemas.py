from pydantic import BaseModel, Field

class OrderCreate(BaseModel):
    product: str = Field(min_length=1, max_length=120)
    quantity: int = Field(gt=0)

class OrderOut(BaseModel):
    id: int
    product: str
    quantity: int

    class Config:
        from_attributes = True
