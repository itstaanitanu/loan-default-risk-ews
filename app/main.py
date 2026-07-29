from fastapi import FastAPI

from app.db.database import Base, engine
from app.api.routes.borrowers import router as borrower_router
from app.api.routes.analyst import router as analyst_router
from app.api.routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Loan Default Early Warning System",
    version="1.0.0",
)


app.include_router(
    borrower_router
)
app.include_router(
    analyst_router
)
app.include_router(
    auth_router
)

@app.get("/")
def health():

    return {
        "status": "running",
        "application": "Loan Default Early Warning System"
    }