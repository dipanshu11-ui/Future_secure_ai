from fastapi import APIRouter
from models import get_career_roadmap
router = APIRouter()
@router.get("/roadmap/{interest}")
def roadmap(interest: str):
    return {"roadmap": get_career_roadmap(interest)}