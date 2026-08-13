"""
第 32 章 · Global Dependencies（全局依赖）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/global-dependencies/

概念：想对"所有接口"都执行某个依赖时，不用一个个写进装饰器，
直接在创建 FastAPI 实例时声明：

    app = FastAPI(dependencies=[Depends(verify_token)])

  * 所有路由（包括子路由）都会先执行这个依赖
  * 和上一章的装饰器依赖一样，返回值不注入接口参数
  * 也可以加到 APIRouter 上做"该路由组全局"

运行：
  uv run fastapi dev tutorial/32_global_dependencies.py

试着访问：
  curl http://127.0.0.1:8000/items/                    -> 422 缺少 X-Token
  curl http://127.0.0.1:8000/items/ -H "X-Token: fake-super-secret-token" -> 200
"""

from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException


def verify_token(x_token: Annotated[str, Header()]):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")
    return {"token": x_token}


# 全局依赖：所有接口都先过 verify_token
app = FastAPI(dependencies=[Depends(verify_token)])


@app.get("/items/")
async def read_items():
    return [{"item": "Foo"}]


@app.get("/users/")
async def read_users():
    return [{"username": "alice"}]
