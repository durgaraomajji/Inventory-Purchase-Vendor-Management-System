from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.dependencies import manager_required

from app.services.report_service import (
    get_purchase_history_by_vendor,
    filter_orders_by_status,
    search_orders_by_product,
    get_orders_with_pagination,
    get_vendor_summary
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/vendor/{vendor_id}")
def purchase_history(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return get_purchase_history_by_vendor(
        vendor_id,
        db
    )


@router.get("/status")
def filter_status(
    status: str,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return filter_orders_by_status(
        status,
        db
    )


@router.get("/search")
def search_product(
    product_name: str,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return search_orders_by_product(
        product_name,
        db
    )


@router.get("/orders")
def pagination(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return get_orders_with_pagination(
        page,
        limit,
        db
    )


@router.get("/summary")
def dashboard_summary(
    db: Session = Depends(get_db),
    current_user=Depends(manager_required)
):

    return get_vendor_summary(db)