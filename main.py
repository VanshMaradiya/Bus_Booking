# main.py
from fastapi import FastAPI, HTTPException
from data import seats, meals, stations, bookings
from models import SeatBookingRequest, MealBookingRequest, CancelBookingRequest

app = FastAPI(title="Sleeper Bus Booking API")

@app.get("/")
def home():
    return {"message": "Sleeper Bus Booking API is running"}

@app.get("/stations")
def get_stations():
    return {
        "stations": stations
    }

@app.get("/seats")
def get_seats():
    return {
        "seats": seats
    }

@app.post("/book-seat")
def book_seat(request: SeatBookingRequest):
    seat = request.seat_number

    if seat not in seats:
        raise HTTPException(status_code=404, detail="Seat not found")

    if seats[seat] == "booked":
        raise HTTPException(status_code=400, detail="Seat already booked")

    booking_id = len(bookings) + 1

    booking = {
        "booking_id": booking_id,
        "seat_number": seat,
        "boarding_point": request.boarding_point,
        "drop_point": request.drop_point,
        "meal": None,
        "status": "confirmed"
    }

    seats[seat] = "booked"
    bookings.append(booking)

    return {
        "message": "Seat booked successfully",
        "booking": booking
    }

@app.post("/book-meal")
def book_meal(request: MealBookingRequest):

    # find booking
    booking = next((b for b in bookings if b["booking_id"] == request.booking_id), None)

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if request.meal_type not in meals:
        raise HTTPException(status_code=400, detail="Invalid meal type")

    booking["meal"] = request.meal_type

    return {
        "message": "Meal added successfully",
        "booking": booking
    }
@app.post("/cancel-booking")
def cancel_booking(request: CancelBookingRequest):

    booking = next((b for b in bookings if b["booking_id"] == request.booking_id), None)

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking["status"] == "cancelled":
        raise HTTPException(status_code=400, detail="Booking already cancelled")

    seat = booking["seat_number"]
    seats[seat] = "available"
    booking["status"] = "cancelled"

    return {
        "message": "Booking cancelled successfully",
        "booking": booking
    }
@app.get("/booking-history")
def booking_history():
    return {
        "bookings": bookings
    }