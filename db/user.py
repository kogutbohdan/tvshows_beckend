from .base import Base,str_unique,primary_key
from sqlalchemy.orm import relationship,Mapped


class User(Base):
    __tablename__="users"
    id:Mapped[primary_key]
    username:Mapped[str_unique]
    email:Mapped[str_unique]
    password:Mapped[str]

    comments:Mapped[list["Comment"]]=relationship(back_populates="user")

    session:Mapped["UserSession | None"]=relationship(
        back_populates="user",
        passive_deletes=True,
        cascade="all",
        lazy="joined"
    )