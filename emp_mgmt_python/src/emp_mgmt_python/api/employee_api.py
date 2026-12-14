from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/emp", tags=["EMPLOYEE"])

@router.get("/get_employees")
def get_employees():
    return {"message": "Get Employees API : Dummy response for testing the API."}