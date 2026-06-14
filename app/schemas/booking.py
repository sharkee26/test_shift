from datetime import date

from pydantic import BaseModel

class BookingCreate(BaseModel):
    room_id: int
    timeslot_id: int
    booking_date: date