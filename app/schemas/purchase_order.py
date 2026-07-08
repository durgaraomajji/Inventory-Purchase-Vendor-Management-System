from pydantic import BaseModel, Field
from typing import Literal
from datetime import date, datetime


class PurchaseOrderCreate(BaseModel):
    vendor_id: int
    product_name: str = Field(..., min_length=2, max_length=150)
    quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    expected_delivery_date: date
    status: Literal[
        "Pending",
        "Approved",
        "Received",
        "Cancelled"
    ] = "Pending"


class PurchaseOrderUpdate(BaseModel):
    product_name: str = Field(..., min_length=2, max_length=150)
    quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    expected_delivery_date: date
    status: Literal[
        "Pending",
        "Approved",
        "Received",
        "Cancelled"
    ]


class PurchaseOrderResponse(BaseModel):
    id: int
    vendor_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    expected_delivery_date: date
    status: str
    created_at: datetime

    class Config:
        from_attributes = True