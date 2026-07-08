from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.vendor import Vendor
from app.models.purchase_order import PurchaseOrder


def get_purchase_history_by_vendor(
    vendor_id: int,
    db: Session
):

    vendor = (
        db.query(Vendor)
        .filter(Vendor.id == vendor_id)
        .first()
    )

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found."
        )

    orders = (
        db.query(PurchaseOrder)
        .filter(PurchaseOrder.vendor_id == vendor_id)
        .order_by(PurchaseOrder.id.desc())
        .all()
    )

    return {
        "vendor": vendor.vendor_name,
        "total_orders": len(orders),
        "orders": orders
    }


def filter_orders_by_status(
    status_value: str,
    db: Session
):

    orders = (
        db.query(PurchaseOrder)
        .filter(
            func.lower(PurchaseOrder.status)
            == status_value.lower()
        )
        .all()
    )

    return orders


def search_orders_by_product(
    product_name: str,
    db: Session
):

    orders = (
        db.query(PurchaseOrder)
        .filter(
            PurchaseOrder.product_name.ilike(
                f"%{product_name}%"
            )
        )
        .all()
    )

    return orders


def get_orders_with_pagination(
    page: int,
    limit: int,
    db: Session
):

    if page < 1:
        page = 1

    if limit < 1:
        limit = 10

    skip = (page - 1) * limit

    total_records = (
        db.query(PurchaseOrder)
        .count()
    )

    orders = (
        db.query(PurchaseOrder)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "total_pages": (
            total_records + limit - 1
        ) // limit,
        "orders": orders
    }


def get_vendor_summary(
    db: Session
):

    vendors = db.query(Vendor).count()

    purchase_orders = db.query(
        PurchaseOrder
    ).count()

    total_amount = (
        db.query(
            func.sum(
                PurchaseOrder.total_amount
            )
        ).scalar()
        or 0
    )

    return {
        "total_vendors": vendors,
        "total_purchase_orders": purchase_orders,
        "total_purchase_amount": total_amount
    }