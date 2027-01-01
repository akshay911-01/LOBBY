from pydantic import BaseModel,EmailStr, ConfigDict, Field

class UserCreate(BaseModel):
    username: str
    email  : EmailStr
    password: str = Field(min_length=8)
class UserResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True )
    user_id : int =  Field(validation_alias="id")
    username :  str
    email : EmailStr
    is_online :  bool

class UserLogin(BaseModel):
    email: EmailStr
    password: str