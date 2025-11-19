import time
from typing import Annotated
from uuid import uuid4

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel

from src.config import settings


class AccessToken(BaseModel):
    iss: str
    sub: str  # JWT spec requires 'sub' to be a string
    aud: str
    exp: float
    iat: float
    nbf: float
    jti: str


class JWTToken(BaseModel):
    access_token: AccessToken


def sign_jwt(user_id: int) -> JWTToken:
    """
    Generate a JWT token for the authenticated user.

    Args:
        user_id: The ID of the user to generate the token for

    Returns:
        JWTToken containing the access token
    """
    now = time.time()
    payload = {
        "iss": "desafio-bank.com.br",
        "sub": str(user_id),  # JWT spec requires 'sub' to be a string
        "aud": "desafio-bank",
        "exp": now + (60 * settings.jwt_access_token_expire_minutes),
        "iat": now,
        "nbf": now,
        "jti": uuid4().hex,
    }
    token = jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)
    return {"access_token": token}


async def decode_jwt(token: str) -> JWTToken | None:
    """
    Decode and validate a JWT token.

    Args:
        token: The JWT token string to decode

    Returns:
        JWTToken if valid, None otherwise
    """
    try:
        decoded_token = jwt.decode(
            token, settings.jwt_secret_key, audience="desafio-bank", algorithms=[settings.jwt_algorithm]
        )
        _token = JWTToken.model_validate({"access_token": decoded_token})
        return _token if _token.access_token.exp >= time.time() else None
    except jwt.PyJWTError:
        return None
    except Exception:
        return None


class JWTBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(JWTBearer, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request) -> JWTToken:
        authorization = request.headers.get("Authorization", "")
        scheme, _, credentials = authorization.partition(" ")

        if credentials:
            if not scheme == "Bearer":
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid authentication scheme.",
                )

            payload = await decode_jwt(credentials)
            if not payload:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid or expired token.",
                )
            return payload
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authorization code.",
            )


async def get_current_user(
    token: Annotated[JWTToken, Depends(JWTBearer())],
) -> dict[str, int]:
    return {"user_id": int(token.access_token.sub)}


def login_required(current_user: Annotated[dict[str, int], Depends(get_current_user)]):
    if not current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return current_user
