from sqlalchemy.orm import Session
from datetime import datetime 
import models, schemas

# ---------------- Cars ----------------
def create_car(db: Session, car: schemas.CarCreate):
    """
    Add a new car to the database.
    """
    db_car = models.Car(**car.dict())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car


def get_cars(db: Session):
    """
    Fetch all cars from the database.
    """
    return db.query(models.Car).all()


def delete_car(db: Session, car_id: int):
    """
    Delete a car from the database.
    - If car does not exist → return None
    - If car is rented (available=False) → return "rented"
    - Else → delete the car
    """
    db_car = db.query(models.Car).filter(models.Car.id == car_id).first()

    if not db_car:
        return None

    if not db_car.available:  # agar car rented hai
        return "rented"

    db.delete(db_car)
    db.commit()
    return db_car


# ---------------- Customers ----------------
def create_customer(db: Session, customer: schemas.CustomerCreate):
    """
    Add a new customer to the database.
    """
    db_customer = models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer


def get_customers(db: Session):
    """
    Fetch all customers from the database.
    """
    return db.query(models.Customer).all()


# ---------------- Rentals ----------------
def create_rental(db: Session, rental: schemas.RentalCreate):
    """
    Create a rental for a car.
    - Check if car exists and is available
    - Calculate total cost = price_per_day * days
    - Mark car as unavailable
    - Save rental in DB
    """
    car = db.query(models.Car).filter(models.Car.id == rental.car_id).first()
    if not car or not car.available:
        return None  # agar car exist nahi karti ya already rented hai

    total_cost = car.price_per_day * rental.days

    db_rental = models.Rental(
        car_id=rental.car_id,
        customer_id=rental.customer_id,
        days=rental.days,
        total_cost=total_cost,
    )

    car.available = False  # car ab rent ho gayi
    db.add(db_rental)
    db.commit()
    db.refresh(db_rental)
    return db_rental


def get_rentals(db: Session):
    """
    Fetch all active rentals (ongoing + returned).
    """
    return db.query(models.Rental).all()


def return_car(db: Session, rental_id: int):  # 👈 function ka naam consistent rakha
    """
    Return a rented car.
    - Check if rental exists
    - If already returned → return None
    - Else set return_date = now
    - Mark car as available
    """
    db_rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not db_rental or db_rental.return_date is not None:
        return None

    # Rental close kar do
    db_rental.return_date = datetime.utcnow()

    # Car available kar do
    car = db.query(models.Car).filter(models.Car.id == db_rental.car_id).first()
    if car:
        car.available = True

    db.commit()
    db.refresh(db_rental)
    return db_rental


# ---------------- Rental History ----------------
def get_car_rental_history(db: Session, car_id: int):
    """
    Get rental history of a specific car.
    """
    return db.query(models.Rental).filter(models.Rental.car_id == car_id).all()


def get_customer_rental_history(db: Session, customer_id: int):
    """
    Get rental history of a specific customer.
    """
    return db.query(models.Rental).filter(models.Rental.customer_id == customer_id).all()


def get_all_rentals(db: Session):
    """
    Get complete rental history (all rentals ever made).
    """
    return db.query(models.Rental).all()





"""
Example flow:
Rental create → sirf start_date, car_id, customer_id save karo. total_cost = NULL.
Car return → system end_date = today set kare.
days = (end_date - start_date).days
total_cost = days * car.daily_rate
"""

def return_rental(db: Session, rental_id: int):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id, models.Rental.return_date == None).first()
    if not rental:
        return None

    # ✅ End date set
    rental.return_date = datetime.utcnow()

    # ✅ Days rented
    days = (rental.return_date - rental.start_date).days or 1

    # ✅ Rent cost calculate
    car = db.query(models.Car).filter(models.Car.id == rental.car_id).first()
    rental.total_cost = days * car.daily_rate

    # ✅ Car available kar do
    car.available = True

    db.commit()
    db.refresh(rental)
    return rental

