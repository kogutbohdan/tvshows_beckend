from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from typing import Annotated


str_unique=Annotated[str,mapped_column(unique=True)]
primary_key=Annotated[int,mapped_column(primary_key=True,autoincrement=True)]

class Base(DeclarativeBase):
    pass