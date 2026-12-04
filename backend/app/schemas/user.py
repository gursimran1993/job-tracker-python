from pydantic import BaseModel, EmailStr, Field, ConfigDict
import uuid
from datetime import datetime
#this is what the user send us while sign up
class UserCreate(BaseModel):
    email: EmailStr
    password : str = Field(min_length=8, max_length=128)
    full_name : str = Field(max_length=100, min_length=1)

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str
    full_name:str
    created_at: datetime
