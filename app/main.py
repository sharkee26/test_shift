from fastapi import FastAPI

from app.db.database import Base
from app.db.database import engine

from app.models.user import User
from app.models.room import Room
from app.models.timeslot import TimeSlot
from app.models.booking import Booking

from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.user import User

from app.schemas.user import UserCreate

from app.auth.auth import (
    create_access_token,
    hash_password,
    verify_password
)

from app.db.dependencies import get_db

from fastapi import HTTPException

from app.auth.auth import get_current_user

from fastapi.security import OAuth2PasswordRequestForm

from app.models.room import Room
from app.schemas.room import RoomCreate

from app.auth.auth import admin_required

from app.schemas.timeslot import TimeSlotCreate

from app.schemas.booking import BookingCreate

from datetime import date

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Meeting Room Service"
)

@app.get("/")
def root():
    return {
        "status": "ok"
    }

@app.get("/users/me")
def get_me(
    current_user=Depends(
        get_current_user
    )
):
    return current_user

@app.get("/rooms")
def get_rooms(
    db: Session = Depends(get_db)
):
    return db.query(Room).all()

@app.get("/timeslots")
def get_timeslots(
    db: Session = Depends(get_db)
):
    return db.query(TimeSlot).all()

@app.post("/auth/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = (
        db.query(User)
        .filter(
            User.username == user.username
        )
        .first()
    )

    if existing_user:
        return {
            "message":
            "User already exists"
        }

    new_user = User(
        username=user.username,
        hashed_password=
        hash_password(user.password),
        role=user.role
    )

    db.add(new_user)

    db.commit()

    return {
        "message":
        "User created"
    }

@app.post("/auth/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(
            User.username == form_data.username
        )
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "sub": user.username,
            "role": user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@app.post("/rooms")
def create_room(
    room: RoomCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    new_room = Room(
        name=room.name
    )

    db.add(new_room)

    db.commit()

    db.refresh(new_room)

    return new_room

@app.post("/timeslots")
def create_timeslot(
    timeslot: TimeSlotCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    new_slot = TimeSlot(
        start_time=timeslot.start_time,
        end_time=timeslot.end_time
    )

    db.add(new_slot)

    db.commit()

    db.refresh(new_slot)

    return new_slot

@app.post("/bookings")
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    user = (
        db.query(User)
        .filter(
            User.username ==
            current_user["username"]
        )
        .first()
    )

    room = (
        db.query(Room)
        .filter(
            Room.id == booking.room_id
        )
        .first()
    )

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    timeslot = (
        db.query(TimeSlot)
        .filter(
            TimeSlot.id ==
            booking.timeslot_id
        )
        .first()
    )

    if not timeslot:
        raise HTTPException(
            status_code=404,
            detail="Time slot not found"
        )

    existing_booking = (
        db.query(Booking)
        .filter(
            Booking.room_id ==
            booking.room_id,

            Booking.timeslot_id ==
            booking.timeslot_id,

            Booking.booking_date ==
            booking.booking_date
        )
        .first()
    )

    if existing_booking:
        raise HTTPException(
            status_code=400,
            detail="Slot already booked"
        )

    new_booking = Booking(
        room_id=booking.room_id,
        timeslot_id=booking.timeslot_id,
        user_id=user.id,
        booking_date=booking.booking_date
    )

    db.add(new_booking)

    db.commit()

    db.refresh(new_booking)

    return new_booking

@app.get("/availability")
def get_availability(
    date: date,
    db: Session = Depends(get_db)
):
    rooms = db.query(Room).all()

    result = []

    for room in rooms:

        room_bookings = (
            db.query(Booking)
            .filter(
                Booking.room_id == room.id,
                Booking.booking_date == date
            )
            .all()
        )

        booked_slots = []

        for booking in room_bookings:

            slot = (
                db.query(TimeSlot)
                .filter(
                    TimeSlot.id ==
                    booking.timeslot_id
                )
                .first()
            )

            booked_slots.append({
                "slot_id": slot.id,
                "start_time": slot.start_time,
                "end_time": slot.end_time
            })

        result.append({
            "room_id": room.id,
            "room_name": room.name,
            "booked_slots": booked_slots
        })

    return result

@app.delete("/bookings/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    user = (
        db.query(User)
        .filter(
            User.username ==
            current_user["username"]
        )
        .first()
    )

    booking = (
        db.query(Booking)
        .filter(
            Booking.id == booking_id
        )
        .first()
    )

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if (
        current_user["role"] != "admin"
        and booking.user_id != user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="You can cancel only your bookings"
        )

    db.delete(booking)

    db.commit()

    return {
        "message": "Booking cancelled"
    }

@app.get("/bookings")
def get_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user["role"] == "admin":

        bookings = (
            db.query(Booking)
            .all()
        )

        return bookings

    user = (
        db.query(User)
        .filter(
            User.username ==
            current_user["username"]
        )
        .first()
    )

    bookings = (
        db.query(Booking)
        .filter(
            Booking.user_id == user.id
        )
        .all()
    )

    return bookings