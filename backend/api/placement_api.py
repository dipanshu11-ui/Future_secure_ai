from fastapi import APIRouter
from models import predict_placement
router = APIRouter()
@router.get("/predict")
def predict(cgpa: float, skills: int, intern: int, back: int):
    return {"chance": predict_placement(cgpa, skills, intern, back)}