from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.dependencies import require_role
from app.db.session import get_db
from app.schemas.doctor import DoctorCreate, DoctorResponse, DoctorUpdate
from app.services.doctor_service import (
    create_doctor,
    get_all_doctors,
    get_doctor_by_id,
    update_doctor,
    delete_doctor
    )

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.models.doctor import Doctor
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentResponse
from app.models.time_slot import TimeSlot
# from fastapi import APIRouter, Depends, HTTPException, status,


router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"]
)


@router.post(
    "/",
    response_model=DoctorResponse,
    status_code=status.HTTP_201_CREATED
)
def add_doctor(
    doctor_data: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        new_doctor = create_doctor(db, doctor_data)
        return new_doctor

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


@router.get(
    "/",
    response_model=list[DoctorResponse]
)

def read_all_doctors(
    specialization : str | None = Query(default=None),
    name : str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=50),
    sort_by: str = Query(
    default="name",
    pattern="^(name|specialization|consultation_fee)$"
    ),
    order: str = Query(
    default="asc",
    pattern="^(asc|desc)$"
    ),
    db: Session = Depends(get_db)
):
    return get_all_doctors(
        db,
        specialization= specialization,
        name=name ,
        page=page,
        size= size,
        sort_by = sort_by,
        order = order                    
    )


@router.get(
    "/me/schedule",
    response_model=list[AppointmentResponse]
)
def read_my_schedule(
    slot_date: date,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("doctor"))
):
    doctor = db.scalar(
        select(Doctor).where(
            Doctor.user_id == current_user.id
        )
    )

    if doctor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found"
        )

    appointments = db.scalars(
        select(Appointment)
        .join(Appointment.slot)
        .options(joinedload(Appointment.slot))
        .where(
            TimeSlot.doctor_id == doctor.id,
            TimeSlot.slot_date == slot_date,
            Appointment.status == "booked"
        )
        .order_by(TimeSlot.start_time)
    ).unique().all()

    return appointments



@router.get(
    "/{doctor_id}",
    response_model=DoctorResponse
)
def read_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):
    try:
        return get_doctor_by_id(db, doctor_id)

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

@router.put(
    "/{doctor_id}",
    response_model=DoctorResponse
)
def edit_doctor(
    doctor_id: int,
    doctor_data: DoctorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        return update_doctor(db, doctor_id, doctor_data)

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

@router.delete(
    "/{doctor_id}",
    status_code=status.HTTP_200_OK
)
def remove_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    try:
        delete_doctor(db, doctor_id)

        return {
            "message": "Doctor deleted successfully"
        }

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )