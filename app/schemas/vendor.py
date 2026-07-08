from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


class VendorCreate(BaseModel):
    vendor_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    address: str = Field(..., min_length=5, max_length=255)


class VendorUpdate(BaseModel):
    vendor_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    address: str = Field(..., min_length=5, max_length=255)
    is_active: bool


class VendorResponse(BaseModel):
    id: int
    vendor_name: str
    email: EmailStr
    phone: str
    address: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True