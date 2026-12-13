from .base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey,func,DateTime
from datetime import datetime


class UserSession(Base):
    __tablename__="usersessions"

    __table_args__={
        "prefixes":["UNLOGGED"]
    }

    session_id:Mapped[str]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())

    user:Mapped["User"]=relationship(
        back_populates="session",
        lazy="joined"
    )