from fastapi import Header, HTTPException

from app.core.security import decode_token


def get_current_user(
    authorization: str = Header(...)
):

    try:

        token = authorization.replace(
            "Bearer ",
            ""
        )

        user = decode_token(token)

        return user


    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token"
        )