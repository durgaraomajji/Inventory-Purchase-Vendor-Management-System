from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db

from app.dependencies import manager_required

from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderUpdate,
    PurchaseOrderResponse
)

from app.services.purchase_service import (
    create_purchase_order,
    get_all_purchase_orders,
    get_purchase_order_by_id,
    update_purchase_order,
    delete_purchase_order
)

router = APIRouter(
    prefix="/purchase-orders",
    tags=["Purchase Order Management"]
)


@router.post(
    "",
    response_model=PurchaseOrderResponse,
    status_code=201
)
def create_order(
    purchase: PurchaseOrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return create_purchase_order(
        db,
        purchase
    )


@router.get(
    "",
    response_model=List[PurchaseOrderResponse]
)
def view_all_orders(
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return get_all_purchase_orders(db)


@router.get(
    "/{order_id}",
    response_model=PurchaseOrderResponse
)
def view_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return get_purchase_order_by_id(
        order_id,
        db
    )


@router.put(
    "/{order_id}",
    response_model=PurchaseOrderResponse
)
def edit_order(
    order_id: int,
    purchase: PurchaseOrderUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return update_purchase_order(
        order_id,
        purchase,
        db
    )


@router.delete(
    "/{order_id}"
)
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return delete_purchase_order(
        order_id,
        db
    )