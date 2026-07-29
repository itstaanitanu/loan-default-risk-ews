from fastapi import APIRouter

from app.core.security import create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    username: str,
    role: str,
    borrower_id: str | None = None
):

    """
    Mock authentication.

    Examples:

    Analyst:
        username=tanya
        role=analyst


    Borrower:
        username=rahul
        role=borrower
        borrower_id=B101
    """


    token = create_access_token(
        {
            "username": username,
            "role": role,
            "borrower_id": borrower_id
        }
    )


    return {
        "access_token": token,
        "token_type": "bearer"
    }