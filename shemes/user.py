from pydantic import BaseModel,EmailStr,Field,ConfigDict
from typing import Annotated

class UserShemeRegistration(BaseModel):
    model_config=ConfigDict(extra="forbid")

    email:EmailStr
    username:Annotated[str,Field(min_length=1,max_length=10)]
    password:Annotated[str,Field(min_length=9)]



class UserShemeAuth(BaseModel):
    model_config=ConfigDict(extra="forbid")
    email:EmailStr
    password:Annotated[str,Field(min_length=9)]