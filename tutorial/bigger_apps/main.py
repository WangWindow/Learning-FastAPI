"""主应用：把各个 router 挂载到这里"""

from fastapi import FastAPI

from .routers import items, users

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}


# 挂载各路由模块
# prefix/tags 已在各自的 APIRouter 上声明，这里不需要重复
app.include_router(users.router)
app.include_router(items.router)
