from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth",tags=["Authentication"])


@auth_router.post("/signup")
async def user_signup():
    return {"sample": "signup complete"}
