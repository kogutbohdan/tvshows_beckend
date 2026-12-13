from fastapi import HTTPException,status,Request
from db.logging import Logging
from datetime import timedelta,datetime,timezone
def check_session(session_id):
    if session_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Cookie is not found"
        )


async def check_session_time(session,db,request:Request):
    if session.created_at+timedelta(hours=8)<datetime.now(timezone.utc):
        db.add(Logging(error="Session is already finished",user_id=session.user_id,ip=request.client.host))
        await db.delete(session)
        await db.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Session is already finished"
        )
