from pydantic import BaseModel,ConfigDict,Field
from typing import Annotated

class CommentSheme(BaseModel):
    model_config=ConfigDict(extra="forbid")

    text:str
    show_id:Annotated[int,Field(ge=0)]


class CommentChangeSheme(BaseModel):
    model_config=ConfigDict(extra="forbid")

    id:Annotated[int,Field(gt=0)]
    text:str