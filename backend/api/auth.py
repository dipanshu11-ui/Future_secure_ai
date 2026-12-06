from fastapi import APIRouter
from database import register, login
router = APIRouter()
@router.post("/register")
def reg(name: str, email: str, password: str, branch: str, year: int):
    return {"success": register(name,email,password,branch,year)}
@router.post("/login")
def log(email: str, password: str):
    u = login(email,password)
    return {"success": bool(u), "user": u}