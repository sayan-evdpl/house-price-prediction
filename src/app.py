from fastapi import FastAPI
from .routes import healthRoutes, modelRoutes

app = FastAPI()

app.include_router(healthRoutes.router, prefix = "/api/v1", tags = ["Health Check"])
app.include_router(modelRoutes.router, prefix = "/api/v1", tags = ["Model Prediction"])
