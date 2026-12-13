from fastapi import APIRouter,Depends,HTTPException,Response,Cookie,Request
from services.user import UserService,create_user_service
from shemes.user import UserShemeRegistration,UserShemeAuth
user_router=APIRouter(prefix="/user",tags=["User"])



@user_router.post("/registraition")
async def registration(response:Response,user_data:UserShemeRegistration,user_service:UserService=Depends(create_user_service)):
    try:
        return await user_service.registration_user(user_data,response)
    except HTTPException as e:
        print("Помлка з регістрацією")
        raise e
    except Exception as e:
        print("500 помилки з регістрацією")
        raise e

@user_router.post("/auth")
async def auth(request:Request,response:Response,user_data:UserShemeAuth,user_service:UserService=Depends(create_user_service)):
    try:
        return await user_service.auth_user(user_data,response,request)
    except HTTPException as e:
        print("Помлка з авторизаціє")
        raise e
    except Exception as e:
        print("500 помилки з авторизацією")
        raise e


@user_router.delete("/logout")
async def logout(response:Response,session_id:str | None=Cookie(default=None),user_service:UserService=Depends(create_user_service)):
    try:
        return await user_service.logout_user(session_id,response)
    except HTTPException as e:
        print("Помлка з виходом")
        raise e
    except Exception as e:
        print("500 помилки з виходом")
        raise e

@user_router.delete("/delete_account")
async def delete_user(request:Request,response:Response,session_id:str | None=Cookie(default=None),user_service:UserService=Depends(create_user_service)):
    try:
        return await user_service.delete_user(session_id,response,request)
    except HTTPException as e:
        print("Помлка з видаленням користувача")
        raise e
    except Exception as e:
        print("500 помилки з видаленням користувача")
        raise e