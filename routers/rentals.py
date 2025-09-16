from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas
from database import get_db

router = APIRouter(prefix="/rentals", tags=["Rentals"])

# ✅ Create a rental
@router.post("/", response_model=schemas.Rental)
def create_rental(rental: schemas.RentalCreate, db: Session = Depends(get_db)):
    db_rental = crud.create_rental(db, rental)
    if not db_rental:
        raise HTTPException(status_code=400, detail="Car not available or invalid ID")
    return db_rental


# ✅ Get all rentals
@router.get("/", response_model=list[schemas.Rental])
def get_all_rentals(db: Session = Depends(get_db)):
    return crud.get_rentals(db)


# ✅ Return a rented car
@router.put("/{rental_id}/return", response_model=schemas.Rental)
def return_rental(rental_id: int, db: Session = Depends(get_db)):
    db_rental = crud.return_car(db, rental_id)  # 👈 correct function name
    if not db_rental:
        raise HTTPException(status_code=400, detail="Rental not found or already returned")
    return db_rental


# ✅ Get rental history of a specific car
@router.get("/car/{car_id}", response_model=list[schemas.Rental])
def rental_history_car(car_id: int, db: Session = Depends(get_db)):
    rentals = crud.get_car_rental_history(db, car_id)
    if not rentals:
        raise HTTPException(status_code=404, detail="No rental history for this car")
    return rentals


# ✅ Get rental history of a specific customer
@router.get("/customer/{customer_id}", response_model=list[schemas.Rental])
def rental_history_customer(customer_id: int, db: Session = Depends(get_db)):
    rentals = crud.get_customer_rental_history(db, customer_id)
    if not rentals:
        raise HTTPException(status_code=404, detail="No rental history for this customer")
    return rentals
