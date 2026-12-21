
from fastapi import APIRouter, Depends, HTTPException, Query,status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.core.dependencies import require_role
from datetime import date

from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentReschedule,
    AppointmentResponse
)

from app.services.appointment_service import (
    book_appointment,
    get_my_appointments,
    cancel_appointment,
    reschedule_appointment,
    get_filtered_appointments
)



router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"]
)


@router.post(
    "/",
    response_model=AppointmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_appointment(
    appointment_data: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("patient"))
):
    try:
        return book_appointment(
            db,
            current_user.id,
            appointment_data
        )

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
    "/me",
    response_model=list[AppointmentResponse]
)
def read_my_appointments(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("patient"))
):
    return get_my_appointments(
        db,
        current_user.id
    )

@router.get(
    "/",
    response_model=list[AppointmentResponse]
)
def read_filtered_appointments(
    status_filter: str | None = Query(
        default=None,
        alias="status",
        pattern="^(booked|cancelled|completed)$"
    ),
    start_date: date | None = Query(default=None),
    end_date: date | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be later than end date"
        )

    return get_filtered_appointments(
        db,
        status=status_filter,
        start_date=start_date,
        end_date=end_date,
        page=page,
        size=size
    )


@router.patch(
    "/{appointment_id}/cancel",
    response_model=AppointmentResponse
)
def cancel_my_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("patient"))
):
    try:
        return cancel_appointment(
            db,
            appointment_id,
            current_user.id
        )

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


@router.patch(
    "/{appointment_id}/reschedule",
    response_model=AppointmentResponse
)
def reschedule_my_appointment(
    appointment_id: int,
    appointment_data: AppointmentReschedule,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("patient"))
):
    try:
        return reschedule_appointment(
            db,
            appointment_id,
            current_user.id,
            appointment_data.slot_id
        )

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
