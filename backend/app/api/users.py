from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.user import UserOut
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_token
from sqlalchemy.ext.asyncio import AsyncSession 
from app.db.session import get_db
from app.models.user import User
router = APIRouter(prefix="/users", tags=["users"])


#retrieves the token from the auth header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


@router.get("/me", response_model= UserOut)
async def get_my_profile(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]):
    print("My profile Endpoint")
    user_id = decode_token(token, "access")
    if user_id is None:
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Could Not Verify",
            headers={"WWW-Authenticate": "Bearer"}
        )
    users = await db.get(User, uuid.UUID(user_id))
    return users