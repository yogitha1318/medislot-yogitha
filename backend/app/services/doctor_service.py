import bcrypt

from sqlalchemy import select , asc, desc

from sqlalchemy.orm import Session , selectinload

from app.models.user import User
from app.models.doctor import Doctor
from app.schemas.doctor import DoctorCreate , DoctorUpdate

from app.core.cache import TTLCache

doctor_cache = TTLCache()

DOCTOR_CACHE_TTL = 600  # 10 minutes

def create_doctor(db: Session, doctor_data: DoctorCreate):

    # Step 1: Check whether email already exists
    existing_user = db.scalar(
        select(User).where(User.email == doctor_data.email)
    )

    if existing_user:
        raise ValueError("Email already registered")

    try:
        # Step 2: Hash the password
        hashed_password = bcrypt.hashpw(
            doctor_data.password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Step 3: Create user object
        new_user = User(
            name=doctor_data.name,
            email=doctor_data.email,
            password_hash=hashed_password,
            role="doctor"
        )

        # Step 4: Add user to database session
        db.add(new_user)

        # Step 5: Generate user ID
        db.flush()

        # Step 6: Create doctor object
        new_doctor = Doctor(
            user_id=new_user.id,
            specialization=doctor_data.specialization,
            consultation_fee=doctor_data.consultation_fee
        )

        # Step 7: Add doctor to database session
        db.add(new_doctor)

        # Step 8: Commit both records
        db.commit()

        # Step 9: Refresh doctor data
        db.refresh(new_doctor)

        doctor_cache.clear()

        return new_doctor

    except Exception:
        db.rollback()
        raise

def get_all_doctors(
    db: Session,
    specialization: str | None = None,
    name: str | None = None,
    page : int = 1,
    size : int = 10,
    sort_by: str = "name",
    order: str = "asc"
):

    cache_key = (
        f"doctors:"
        f"{specialization}:"
        f"{name}:"
        f"{page}:"
        f"{size}:"
        f"{sort_by}:"
        f"{order}"
    )

    cached_doctors = doctor_cache.get(cache_key)

    if cached_doctors is not None:
        return cached_doctors

    query = select(Doctor).options(
        selectinload(Doctor.user)
    )

    # Filter doctors by specialization
    if specialization:
        query = query.where(
            Doctor.specialization.ilike(specialization)
        )

    # Search doctors by name
    if name:
        query = query.join(Doctor.user).where(
            User.name.ilike(f"%{name}%")
        )


    # Apply sorting
    if sort_by == "name":
        query = query.join(Doctor.user)
        sort_column = User.name
    elif sort_by == "specialization":
        sort_column = Doctor.specialization
    else:
        sort_column = Doctor.consultation_fee

    if order == "desc":
        query = query.order_by(desc(sort_column), asc(Doctor.id))
    else:
        query = query.order_by(asc(sort_column), asc(Doctor.id))    


    # Calculate how many records to skip
    offset = (page - 1) * size

    # Apply pagination
    query = query.offset(offset).limit(size)

    doctors = db.scalars(query).all()

    doctor_cache.set(
        cache_key,
        doctors,
        DOCTOR_CACHE_TTL
    )


    return doctors

def get_doctor_by_id(db: Session, doctor_id: int):

    doctor = db.scalar(
        select(Doctor)
        .options(selectinload(Doctor.user))
        .where(Doctor.id == doctor_id)
    )

    if doctor is None:
        raise LookupError("Doctor not found")

    return doctor


def update_doctor(
    db: Session,
    doctor_id: int,
    doctor_data: DoctorUpdate
):

    doctor = get_doctor_by_id(db, doctor_id)

    update_data = doctor_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    # Update user information
    if "name" in update_data:
        doctor.user.name = update_data["name"]

    if "email" in update_data:

        existing_user = db.scalar(
            select(User).where(
                User.email == update_data["email"],
                User.id != doctor.user_id
            )
        )

        if existing_user:
            raise ValueError("Email already registered")

        doctor.user.email = update_data["email"]

    # Update doctor information
    if "specialization" in update_data:
        doctor.specialization = update_data["specialization"]

    if "consultation_fee" in update_data:
        doctor.consultation_fee = update_data["consultation_fee"]

    try:
        db.commit()
        db.refresh(doctor)
        doctor_cache.clear()

    except Exception:
        db.rollback()
        raise

    return doctor

def delete_doctor(db: Session, doctor_id: int):

    doctor = get_doctor_by_id(db, doctor_id)

    try:
        db.delete(doctor)
        db.commit()
        doctor_cache.clear()

    except Exception:
        db.rollback()
        raise