from fastapi import FastAPI
from backend.api import auth, career_api, placement_api
app = FastAPI()
app.include_router(auth.router, prefix="/auth")
app.include_router(career_api.router, prefix="/career")
app.include_router(placement_api.router, prefix="/placement")
@app.get("/")
def home(): return {"msg": "Backend Chal Raha Hai"}