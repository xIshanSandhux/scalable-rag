from fastapi import APIRouter

from backend.api.auth import auth_router

router = APIRouter()

# auth router
router.include_router(auth_router)


