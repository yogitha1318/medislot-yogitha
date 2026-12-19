
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.core.dependencies import require_role

from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentReschedule,
    AppointmentResponse
)

from app.services.appointment_service import (
    book_appointment,
    get_my_appointments,
    cancel_appointment,
    reschedule_appointment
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
