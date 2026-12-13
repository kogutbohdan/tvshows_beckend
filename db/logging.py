from .base import Base,primary_key
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import func,ForeignKey,DateTime
from datetime import datetime

class Logging(Base):
    __tablename__="logs"
    id:Mapped[primary_key]
    error:Mapped[str]
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))
    is_try_login:Mapped[bool]=mapped_column(default=False)
    is_need_check:Mapped[bool]=mapped_column(default=lambda ctx:ctx.get_current_parameters()["is_try_login"])
    ip:Mapped[str]
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())


