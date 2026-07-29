from datetime import datetime, timedelta

from jose import jwt


SECRET_KEY = "loan-risk-secret-key"
ALGORITHM = "HS256"


def create_access_token(
    data: dict,
    expires_minutes: int = 30
):

    token_data = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=expires_minutes
    )

    token_data.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
        token_data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_token(token: str):

    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )