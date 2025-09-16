from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from datetime import datetime
# from typing import Optional

# ----- Car -----
class CarBase(BaseModel):
    brand: str
    model: str
    price_per_day: float

class CarCreate(CarBase):
    pass

class Car(CarBase):
    id: int
    available: bool
    class Config:
        orm_mode = True


# ----- Customer -----
class CustomerBase(BaseModel):
    name: str
    email: str
    phone: str

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    class Config:
        orm_mode = True


# ----- Rental -----
class RentalBase(BaseModel):
    car_id: int
    customer_id: int
    days: int

class RentalCreate(RentalBase):
    pass

class Rental(RentalBase):
    id: int
    total_cost: float
    rental_date: datetime
    return_date: Optional[datetime] = None
    class Config:
        orm_mode = True




