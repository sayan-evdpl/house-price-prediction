from fastapi import status
from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "ml_models" / "housePricePrediction.pkl"
model = joblib.load(MODEL_PATH)

FEATURE_NAME_MAP = {
    "number_of_bedrooms": "number of bedrooms",
    "number_of_bathrooms": "number of bathrooms",
    "living_area": "living area",
    "lot_area": "lot area",
    "number_of_floors": "number of floors",
    "waterfront_present": "waterfront present",
    "number_of_views": "number of views",
    "condition_of_the_house": "condition of the house",
    "grade_of_the_house": "grade of the house",
    "area_of_the_house_excluding_basement": "Area of the house(excluding basement)",
    "area_of_the_basement": "Area of the basement",
    "postal_code": "Postal Code",
    "lattitude": "Lattitude",
    "longitude": "Longitude",
    "living_area_renov": "living_area_renov",
    "lot_area_renov": "lot_area_renov",
    "Number_of_schools_nearby": "Number of schools nearby",
    "Distance_from_the_airport": "Distance from the airport",
    "House_Age": "House_Age",
    "Years_Since_Renovation": "Years_Since_Renovation",
}

async def model_predict(input_data):
    if not isinstance(input_data, pd.DataFrame):
        if hasattr(input_data, "model_dump"):
            input_data = input_data.model_dump()

        else:
            input_data = input_data.dict()

        input_data = pd.DataFrame([input_data])

    input_data = input_data.rename(columns=FEATURE_NAME_MAP)
    input_data = input_data.reindex(columns=list(model.feature_names_in_))

    prediction = model.predict(input_data)

    if prediction is None:
        return {
            "statusCode": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "message": "Model prediction failed",
            "input_data": input_data.to_dict(orient="records"),
        }

    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Model prediction successful",
        "input_data": input_data.to_dict(orient="records"),
        "prediction": f"₹{prediction[0]:,.2f}"
    }
