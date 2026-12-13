from .base import Base,primary_key
from sqlalchemy.orm import relationship,Mapped,mapped_column
from sqlalchemy import ForeignKey,CheckConstraint


class Comment(Base):
    __tablename__="comments"
    id:Mapped[primary_key]
    text:Mapped[str]
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    show_id:Mapped[int]
    user:Mapped["User"]=relationship(back_populates="comments")