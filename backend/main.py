import backend.api.router as main_router
from fastapi import FastAPI
app = FastAPI()


# main router
app.include_router(main_router.router)

