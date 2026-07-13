from fastapi import APIRouter
from pydantic import BaseModel
from ..controllers import modelControllers


class userInput(BaseModel):
    number_of_bedrooms: int
    number_of_bathrooms: int
    living_area: int
    lot_area: int
    number_of_floors: int
    waterfront_present: int
    number_of_views: int
    condition_of_the_house: int
    grade_of_the_house: int
    area_of_the_house_excluding_basement: int
    area_of_the_basement: int
    postal_code: int
    lattitude: float
    longitude: float
    living_area_renov: int
    lot_area_renov: int
    Number_of_schools_nearby: int
    Distance_from_the_airport: int
    House_Age: int
    Years_Since_Renovation: int

router = APIRouter()

@router.post("/predict", tags = ["Model Prediction"])
async def predict_route(userInput: userInput):
    return await modelControllers.model_predict(userInput)
