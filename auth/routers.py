from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_db
from .schemas import LoginRequest, LoginResponse, TokenResponse
from . import services
from core.security import decode_access_token
from core.dependencies import oauth2_scheme


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)

@router.post(
    "/login",
    response_model=TokenResponse,
)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Handles user login by validating credentials and returning a user token.
    Args:
        payload (LoginRequest): The login request containing user credentials.
        db (AsyncSession, optional): The database session dependency. Defaults to the result of get_db.
    Returns:
        str: A user token if the login is successful.
    Raises:
        HTTPException: If the login fails due to invalid credentials, a 401 UNAUTHORIZED error is raised with a detailed message.
    """
    
    try:
        user_token = await services.login_user(
            db,
            email=payload.email,
            password=payload.password,
        )
        return user_token

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
        )

@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    token: str = Depends(oauth2_scheme),  # oauth2_scheme: Extracts the Bearer token from the Authorization header
    db: AsyncSession = Depends(get_db),
):
    """
    Logout the authenticated user by invalidating their session.
    This endpoint handles user logout by decoding the provided OAuth2 bearer token,
    extracting the session ID, and invalidating the associated session in the database.
    Args:
        token (str): The OAuth2 bearer token extracted from the Authorization header.
                     Used to identify the user's session.
        db (AsyncSession): An asynchronous database session dependency for database operations.
    Returns:
        None
    Raises:
        HTTPException: If the provided token is invalid or cannot be decoded,
                       returns a 401 Unauthorized status with detail "Invalid token".
    Example:
        GET /logout
        Authorization: Bearer <valid_access_token>
    """
    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    session_id = payload.get("sid")

    session = await services.logout_user(db, int(session_id))

    return

