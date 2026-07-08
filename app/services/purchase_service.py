from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.vendor import Vendor
from app.models.purchase_order import PurchaseOrder

from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderUpdate
)


def create_purchase_order(
    db: Session,
    purchase: PurchaseOrderCreate
):

    vendor = (
        db.query(Vendor)
        .filter(Vendor.id == purchase.vendor_id)
        .first()
    )

    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor not found."
        )

    if not vendor.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot create purchase order for an inactive vendor."
        )

    total_amount = (
        purchase.quantity *
        purchase.unit_price
    )

    new_order = PurchaseOrder(
        vendor_id=purchase.vendor_id,
        product_name=purchase.product_name,
        quantity=purchase.quantity,
        unit_price=purchase.unit_price,
        total_amount=total_amount,
        expected_delivery_date=purchase.expected_delivery_date,
        status=purchase.status
    )

    db.add(new_order)

    db.commit()

    db.refresh(new_order)

    return new_order


def get_all_purchase_orders(
    db: Session
):

    orders = (
        db.query(PurchaseOrder)
        .order_by(PurchaseOrder.id)
        .all()
    )

    return orders


def get_purchase_order_by_id(
    order_id: int,
    db: Session
):

    order = (
        db.query(PurchaseOrder)
        .filter(PurchaseOrder.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Purchase order not found."
        )

    return order


def update_purchase_order(
    order_id: int,
    purchase: PurchaseOrderUpdate,
    db: Session
):

    order = (
        db.query(PurchaseOrder)
        .filter(PurchaseOrder.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Purchase order not found."
        )

    if order.status == "Received":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Received purchase orders cannot be edited."
        )

    order.product_name = purchase.product_name
    order.quantity = purchase.quantity
    order.unit_price = purchase.unit_price
    order.total_amount = (
        purchase.quantity *
        purchase.unit_price
    )
    order.expected_delivery_date = (
        purchase.expected_delivery_date
    )
    order.status = purchase.status

    db.commit()

    db.refresh(order)

    return order


def delete_purchase_order(
    order_id: int,
    db: Session
):

    order = (
        db.query(PurchaseOrder)
        .filter(PurchaseOrder.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Purchase order not found."
        )

    db.delete(order)

    db.commit()

    return {
        "message": "Purchase order deleted successfully."
    }