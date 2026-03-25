from pydantic import BaseModel
from typing import Optional

class SeatBookingRequest(BaseModel):
    seat_number: str
    boarding_point: str
    drop_point: str

class MealBookingRequest(BaseModel):
    booking_id: int
    meal_type: str

class CancelBookingRequest(BaseModel):
    booking_id: int