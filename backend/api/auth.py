from fastapi import APIRouter
from backend.models.auth_models import UserSignup
auth_router = APIRouter(prefix="/auth",tags=["Authentication"])


@auth_router.post("/signup")
async def user_signup(request: UserSignup):
    print(request)
    return {"sample": "signup complete"}
