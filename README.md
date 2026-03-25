# Sleeper Bus Booking API

A fully functional FastAPI-based backend project that simulates a sleeper bus booking system.  
This API allows users to view available seats, book seats, add meals, cancel bookings, and check booking history.

---

# Project Overview

This project is designed to demonstrate backend development skills using FastAPI.  
It simulates real-world bus booking operations using in-memory data structures.

---
# Features

- View all stations
- View seat availability
- Book a seat
- Add meal to booking
- Cancel booking
- View booking history
- Input validation using Pydantic
- Proper error handling

---

# Tech Stack

Technology | Description

Python - Programming language
FastAPI - Web framework
Pydantic - Data validation
Uvicorn - ASGI server

---

# Data Handling

- Dictionary → seats
- List → bookings

Check seat availability, Create booking, Store in list
No database → simple but temporary


# Error Handling

- HTTPException


# Testing

- Thunder Client


# Running the Application

- uvicorn main:app --reload