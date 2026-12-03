from datetime import datetime, date
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, EmailStr,field_validator

class UserBase(BaseModel):

    full_name : str = Field(min_length=3, max_length=100)
    email : EmailStr
    phone : str | None = Field(default=None, pattern=r"^\+?[0-9]{10,15}$")
    gender : Literal['male', 'female', 'other'] | None= None
    date_of_birth : date | None = None
    address : str | None = None
    city : str | None = Field(default=None, max_length=100)
    state : str | None = Field(default=None, max_length=100)
    designation : str | None = Field(default=None, max_length=100)
    department : str | None = Field(default=None, max_length=100)

    @field_validator("date_of_birth")
    @classmethod
    def validate_dob(cls, value):

        if value and value > date.today():
            raise ValueError("Invalid date of birth")

        return value


class UserCreate(UserBase):
    password : str = Field(min_length=8, max_length=128)
    role : Literal["admin", "user"] = "user"

    is_active : bool = True

class UserUpdate(UserBase):
    password : str | None = Field(default=None, min_length=8, max_length=128)
    role : Literal["admin", "user"] = "user"

    is_active : bool = True    

class UserResponse(UserBase):
    id : str
    role : str
    is_active: str
    created_at: str
    updated_at: str

    model_config = ConfigDict(
        from_attributes=True
    )

class UserListResponse(BaseModel):
    total : int
    page : int
    limit : int

    total_page : int

    items : list[UserResponse]


