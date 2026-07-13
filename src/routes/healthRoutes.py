from fastapi import APIRouter
from ..controllers import healthControllers

router = APIRouter()

# router.add_api_route("/health", healthControllers.health_check, methods = ["GET"], tags = "Health Check")

# same thing but with the decorator syntax

@router.get("/health", tags = ["Health Check"])
def health_check_route():
    return healthControllers.health_check()
