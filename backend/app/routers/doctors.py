from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.doctor import DoctorCreate, DoctorResponse, DoctorUpdate
from app.services.doctor_service import (
    create_doctor,
    get_all_doctors,
    get_doctor_by_id,
    update_doctor,
    delete_doctor
    )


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
    db: Session = Depends(get_db)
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
    db: Session = Depends(get_db)
):
    return get_all_doctors(db)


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
    db: Session = Depends(get_db)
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
    db: Session = Depends(get_db)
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