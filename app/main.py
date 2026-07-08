from fastapi import FastAPI

from app.database import Base, engine

from app.models.user import User
from app.models.vendor import Vendor
from app.models.purchase_order import PurchaseOrder

from app.routers import (
    auth,
    vendors,
    purchase_orders,
    reports
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Purchase & Vendor Management System",
    version="1.0.0",
    description="FastAPI Backend for Inventory Purchase & Vendor Management"
)

app.include_router(auth.router)
app.include_router(vendors.router)
app.include_router(purchase_orders.router)
app.include_router(reports.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Inventory Purchase & Vendor Management System API",
        "status": "Running Successfully"
    }