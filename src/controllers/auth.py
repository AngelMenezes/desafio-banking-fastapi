"""Authentication controller endpoints."""

from fastapi import APIRouter

from src.schemas.auth import LoginIn
from src.security import sign_jwt
from src.views.auth import LoginOut

router = APIRouter(prefix="/auth")


@router.post(
    "/login",
    response_model=LoginOut,
    summary="User login",
    description="Authenticate a user and generate a JWT access token.",
    response_description="JWT access token for API authentication",
)
async def login(data: LoginIn):
    """
    Authenticate user and generate JWT token.

    **Note:** This is a simplified authentication for demonstration purposes.
    In production, you should:
    - Validate user credentials (username/password)
    - Check user exists in database
    - Verify password hash
    - Implement rate limiting
    - Add refresh tokens

    **Request body:**
    - **user_id**: User ID to authenticate

    **Response:**
    - **access_token**: JWT token valid for 30 minutes

    Use this token in the Authorization header:
    ```
    Authorization: Bearer <access_token>
    ```
    """
    return sign_jwt(user_id=data.user_id)
