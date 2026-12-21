
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.core.dependencies import require_role

from app.schemas.time_slot import (
    TimeSlotCreate,
    TimeSlotResponse
)

from app.services.slot_service import (
    create_slots,
    get_doctor_slots
)

from app.schemas.time_slot import TimeSlotUpdate

from app.services.slot_service import (
    update_slot,
    delete_slot
)


router = APIRouter(
    prefix="/doctors",
    tags=["Time Slots"]
)


@router.post(
    "/{doctor_id}/slots",
    response_model=list[TimeSlotResponse],
    status_code=status.HTTP_201_CREATED
)
def generate_doctor_slots(
    doctor_id: int,
    slot_data: TimeSlotCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        return create_slots(db, doctor_id, slot_data)

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


@router.get(
    "/{doctor_id}/slots",
    response_model=list[TimeSlotResponse]
)
def read_doctor_slots(
    doctor_id: int,
    slot_date: date,
    db: Session = Depends(get_db)
):
    try:
        return get_doctor_slots(
            db,
            doctor_id,
            slot_date
        )

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

@router.put(
    "/slots/{slot_id}",
    response_model=TimeSlotResponse
)
def edit_slot(
    slot_id: int,
    slot_data: TimeSlotUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        return update_slot(db, slot_id, slot_data)

    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


@router.delete(
    "/slots/{slot_id}"
)
def remove_slot(
    slot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        delete_slot(db, slot_id)

        return {
            "message": "Time slot deleted successfully"
        }

    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )