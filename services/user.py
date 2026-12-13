import secrets

from datetime import datetime,timezone,timedelta

from sqlalchemy import select,func,update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload
from fastapi import Depends,Response,HTTPException,status,Request
from db.settings import get_db
from db.user import User
from db.user_session import UserSession
from db.logging import Logging
from db.blocked_hosts import BlockedHost
from shemes.user import UserShemeRegistration,UserShemeAuth
from .service import Service
from .validation import check_user_uniqueness
from .security_password import hash,verify
from .check_session import check_session_time,check_session

class UserService(Service):

    async def create_session(self,response:Response,user:User):
        session_id=secrets.token_urlsafe(32)

        if user.session is not None:
            await self.db.delete(user.session)

        while await self.db.get(UserSession,session_id):
            session_id=secrets.token_urlsafe(32)


        response.set_cookie(
            key="session_id",
            value=session_id,
            max_age=60*60*8,
            httponly=True,
            samesite="strict",
            secure=True
        )

        session=UserSession(session_id=session_id,user=user)
        self.db.add(session)

    async def block_ips(self,request:Request,user:User):
        if user is not None:
            self.db.add(Logging(error="Email or passwors is not correct",user_id=user.id,ip=request.client.host,is_try_login=True))
            await self.db.commit()
            minutes_ago=datetime.now(timezone.utc)-timedelta(minutes=30)
            logs_count=await self.db.scalar(select(func.count(Logging.id)).where(Logging.is_try_login==True,
                                                                                 Logging.user_id==user.id,
                                                                                 Logging.is_need_check==True,
                                                                                 Logging.ip==request.client.host,
                                                                                 Logging.created_at>=minutes_ago))
            print(logs_count)
            if logs_count>5:
                await self.db.execute(update(Logging).values(is_need_check=False).where(
                    Logging.is_try_login==True,
                    Logging.user_id==user.id,
                    Logging.is_need_check==True,
                    Logging.ip==request.client.host,
                    Logging.created_at>=minutes_ago
                ))
                self.db.add(BlockedHost(ip=request.client.host,user_id=user.id))
                await self.db.commit()
                    

    async def check_block_user(self,request:Request,user:User):
        block_count=await self.db.scalar(select(func.count(BlockedHost.id)).where(BlockedHost.ip==request.client.host,
                                                            BlockedHost.user_id==user.id))
        time_for_wait=15*block_count
        minutes_ago=datetime.now(timezone.utc)-timedelta(minutes=15*block_count)
        if (await self.db.scalars(select(BlockedHost).where(BlockedHost.ip==request.client.host,
                                                            BlockedHost.user_id==user.id,
                                                            BlockedHost.full==True))).all():
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Account is blocked for you"
            )
        if (await self.db.scalars(select(BlockedHost).where(BlockedHost.ip==request.client.host,
                                                            BlockedHost.user_id==user.id,
                                                            BlockedHost.created_at>minutes_ago))).all():
            if block_count>=10:
                self.db.add(BlockedHost(ip=request.client.host,user_id=user.id,full=True))
                await self.db.commit()
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Account is blocked wait {time_for_wait} minutes"
            )

    async def registration_user(self,user_data:UserShemeRegistration,response:Response):
        await check_user_uniqueness(self.db,user_data)

        user=User(username=user_data.username,email=user_data.email,password=hash(user_data.password),session=None)

        await self.create_session(response,user)

        self.db.add(user)

        return {
            "detail":"Registration successefull"
        }
    
    async def auth_user(self,user_data:UserShemeAuth,response:Response,request:Request):
        user=await self.db.scalar(select(User)
                                  .options(joinedload(User.session))
                                  .filter_by(email=user_data.email))
        if user is not None:
            await self.check_block_user(request,user)
        if user is None or not verify(user_data.password,user.password):
            await self.block_ips(request,user)
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email or passwors is not correct"
            )

        await self.create_session(response,user)
        return {
           "detail":"Authentification successefull" 
        }

    async def logout_user(self,session_id:str | None,response:Response):
        check_session(session_id)
        
        session=await self.db.get(UserSession,session_id)
        await self.db.delete(session)

        response.delete_cookie(
            key="session_id",
            httponly=True,
            secure=True,
            samesite="strict"
        )

        return{
            "detail":"Logout successefull"
        }

    async def delete_user(self,session_id:str | None,response:Response,request:Request):
        check_session(session_id)


        session=await self.db.get(UserSession,session_id)

        await check_session_time(session,self.db,request)
        await self.db.delete(session.user)

        response.delete_cookie(
            key="session_id",
            httponly=True,
            secure=True,
            samesite="strict"
        )

        return {
            "detail":"Account is dellited successefull"
        }




async def check_auth(db,session_id,request:Request):
    user_session=None
    if session_id is not None:
        user_session=await db.get(UserSession,session_id)
    if user_session is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User is not authenticated"
        )
    await check_session_time(user_session,db,request)
    return user_session

async def create_user_service(db:AsyncSession=Depends(get_db)):
    return UserService(db)