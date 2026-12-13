from fastapi import HTTPException,status
from sqlalchemy import select
from db.user import User
from shemes.user import UserShemeRegistration
from .service import Service

    
async def check_user_uniqueness(db,user_data:UserShemeRegistration):
    such_username_exist=(await db.scalar(select(User).filter_by(username=user_data.username))) is not None
    such_email_exist=(await db.scalar(select(User).filter_by(email=user_data.email))) is not None
    
    if such_username_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Such user already registred"
        )
    
    if such_email_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Such email already registred"
        )