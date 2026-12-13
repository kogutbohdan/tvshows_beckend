from .base import Base,primary_key
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import DateTime,func,ForeignKey
from datetime import datetime

class BlockedHost(Base):
    __tablename__="blockedhosts"
    id:Mapped[primary_key]
    ip:Mapped[str]
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    full:Mapped[bool]=mapped_column(default=False)
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())