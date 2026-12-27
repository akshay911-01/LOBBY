from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email  : str
class Userresponse(BaseModel):
    user_id : int
    username :  str
    email : str
    is_online : bool