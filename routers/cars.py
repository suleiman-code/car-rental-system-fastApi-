from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas
from database import get_db

router = APIRouter(prefix="/cars", tags=["Cars"])

@router.post("/", response_model=schemas.Car)
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db)):
    return crud.create_car(db, car)

@router.get("/", response_model=list[schemas.Car])
def read_cars(db: Session = Depends(get_db)):
    return crud.get_cars(db)

# ✅ Car delete endpoint
@router.delete("/{car_id}", response_model=schemas.Car)
def delete_car(car_id: int, db: Session = Depends(get_db)):
    result = crud.delete_car(db, car_id)

    if result is None:
        raise HTTPException(status_code=404, detail="Car not found")
    if result == "rented":
        raise HTTPException(status_code=400, detail="Car is currently rented and cannot be deleted")

    return result
