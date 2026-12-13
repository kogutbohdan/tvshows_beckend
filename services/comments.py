from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from fastapi import Depends,HTTPException,status,Request
from db.settings import get_db
from db.comment import Comment
from db.logging import Logging
from shemes.comment import CommentSheme,CommentChangeSheme

from .service import Service
from .user import check_auth


class CommentsService(Service):
    async def check_comment_owner(self,session_id:str,comment_id:int,request:Request):
        user_session=await check_auth(self.db,session_id,request)
        comment=await self.db.get(Comment,comment_id)
        if comment is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Comment not found"
            )
        if comment.user_id!=user_session.user_id:
            self.db.add(Logging(error="You can't change this comment",user_id=user_session.user_id,ip=request.client.host))
            await self.db.commit()
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can't change this comment"
            )
        return comment
    
    async def create_comment(self,session_id:str,comment_data:CommentSheme,request:Request):
        user_session=await check_auth(self.db,session_id,request)
        comment=Comment(text=comment_data.text,show_id=comment_data.show_id,user=user_session.user)
        self.db.add(comment)
        return {
            "detail":"comment was created"
        }
    
    async def get_comments(self,show_id):
        comments=(await self.db.scalars(select(Comment).options(joinedload(Comment.user)).filter_by(show_id=show_id))).all()
        return[{
            "id":comment.id,
            "username":comment.user.username,
            "text":comment.text
        } for comment in comments]

    async def update_comment(self,session_id:str,comment_data:CommentChangeSheme,request:Request):
        comment=await self.check_comment_owner(session_id,comment_data.id,request)
        comment.text=comment_data.text
        return {
            "detail":"comment was changed"
        }

    async def delete_comment(self,session_id:str,comment_id:int,request:Request):
        comment=await self.check_comment_owner(session_id,comment_id,request)
        await self.db.delete(comment)
        return {
            "detail":"comment was deleted"
        }


def create_comments_service(db: AsyncSession = Depends(get_db)):
    return CommentsService(db)