from fastapi import APIRouter,Query,Depends,HTTPException,Cookie,Request
from services.comments import Comment,create_comments_service
from shemes.comment import CommentSheme,CommentChangeSheme

comments_router=APIRouter(prefix="/comments",tags=["Comments"])

@comments_router.get("/")
async def get_comments(show_id:int=Query(ge=0),comment_service:Comment=Depends(create_comments_service)):
    try:
        return await comment_service.get_comments(show_id)
    except Exception as e:
        print("Помлка з отриманням коментарів")
        raise e

@comments_router.post("/send")
async def create_comment(request:Request,data_comment:CommentSheme,session_id:str | None=Cookie(default=None),comment_service:Comment=Depends(create_comments_service)):
    try:
        return await comment_service.create_comment(session_id,data_comment,request)
    except HTTPException as e:
        print("Помилка в автентифікації при відправленні повідомлення")
        raise e
    except Exception as e:
        print("Помилка 500 при відправленні повідомлення")
        raise e

@comments_router.put("/change")
async def update_comment(request:Request,data_comment:CommentChangeSheme,session_id:str | None=Cookie(default=None),comment_service:Comment=Depends(create_comments_service)):
    try:
        return await comment_service.update_comment(session_id,data_comment,request)
    except HTTPException as e:
        print("Проблема з оновленням коментаря")
        raise e
    except Exception as e:
        print("500 Проблема з оновленням коментаря")
        raise e

@comments_router.delete("/delete")
async def delete_comment(request:Request,comment_id:int=Query(gt=0),session_id:str | None=Cookie(default=None),comment_service:Comment=Depends(create_comments_service)):
    try:
        return await comment_service.delete_comment(session_id,comment_id,request)
    except HTTPException as e:
        print("Проблема з видаленням коментаря")
        raise e
    except Exception as e:
        print("500 Проблема з видаленням коментаря")
        raise e
