from pydantic import BaseModel

class TimeSlotCreate(BaseModel):
    start_time: str
    end_time: str

class TimeSlotResponse(BaseModel):
    id: int
    start_time: str
    end_time: str

    class Config:
        from_attributes = True