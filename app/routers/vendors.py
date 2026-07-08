from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db

from app.dependencies import admin_required

from app.schemas.vendor import (
    VendorCreate,
    VendorUpdate,
    VendorResponse
)

from app.services.vendor_service import (
    create_vendor,
    get_all_vendors,
    get_vendor_by_id,
    update_vendor,
    delete_vendor
)

router = APIRouter(
    prefix="/vendors",
    tags=["Vendor Management"]
)


@router.post(
    "",
    response_model=VendorResponse,
    status_code=201
)
def create_new_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return create_vendor(
        db,
        vendor
    )


@router.get(
    "",
    response_model=List[VendorResponse]
)
def view_all_vendors(
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return get_all_vendors(db)


@router.get(
    "/{vendor_id}",
    response_model=VendorResponse
)
def view_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return get_vendor_by_id(
        vendor_id,
        db
    )


@router.put(
    "/{vendor_id}",
    response_model=VendorResponse
)
def edit_vendor(
    vendor_id: int,
    vendor: VendorUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return update_vendor(
        vendor_id,
        vendor,
        db
    )


@router.delete(
    "/{vendor_id}"
)
def remove_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return delete_vendor(
        vendor_id,
        db
    )