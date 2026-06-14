from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.db.database import Base

class TimeSlot(Base):
    __tablename__ = "time_slots"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    start_time = Column(
        String,
        nullable=False
    )

    end_time = Column(
        String,
        nullable=False
    )