from fastapi import FastAPI, Request,HTTPException,status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from routers.user_router import user_router
from routers.comments_router import comments_router
import uvicorn

app=FastAPI()



@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request:True,
    exc:RequestValidationError
):
        error=exc.errors()[0]
        return JSONResponse(
              status_code=422,
              content={
                    "detail": error["msg"]
              }
        )

app.include_router(user_router)
app.include_router(comments_router)

if __name__=="__main__":
    uvicorn.run("main:app",reload=True,host="0.0.0.0",ssl_keyfile="key.pem",ssl_certfile="cert.pem")