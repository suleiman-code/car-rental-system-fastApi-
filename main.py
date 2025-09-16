# import os
# from fastapi import FastAPI
# from database import Base, engine, SQLALCHEMY_DATABASE_URL
# import models

# ---- DB reset (dev mode only) ----
# DB_FILE = SQLALCHEMY_DATABASE_URL.replace("sqlite:///", "")
# if os.path.exists(DB_FILE):
#     os.remove(DB_FILE)

# # # Naya DB create
# Base.metadata.create_all(bind=engine)

# # FastAPI app
# app = FastAPI(title="Car Rental API 🚗")

# # Routers import
# from routers import cars, customers, rentals
# app.include_router(cars.router)
# app.include_router(customers.router)
# app.include_router(rentals.router)

# @app.get("/")
# def home():
#     return {"message": "Car Rental API is running 🚗"}







from fastapi import FastAPI
from database import Base, engine
import models

# ✅ Sirf tables create karo agar pehle se na bane ho
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(title="Car Rental API 🚗")

# Routers import
from routers import cars, customers, rentals
app.include_router(cars.router)
app.include_router(customers.router)
app.include_router(rentals.router)

@app.get("/")
def home():
    return {"message": "Car Rental API is running 🚗"}




