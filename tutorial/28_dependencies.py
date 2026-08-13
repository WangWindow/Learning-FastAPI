"""
第 13 章 · Dependencies（依赖注入）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/

概念：依赖注入 = 让 FastAPI 自动准备你的函数需要的"依赖"。
写一个普通函数作为依赖，用 Depends() 声明，FastAPI 会在请求到达时
自动调用它、把结果"注入"给你的路径操作函数。

好处：
  * 共享逻辑（认证、数据库连接、公共参数）
  * 减少代码重复
  * 依赖自己的参数/校验也会进入 OpenAPI 文档

关键点：
  * Depends(函数名) —— 不调用它，只传函数引用
  * 依赖函数可以像路径操作函数一样声明参数（包括嵌套依赖）
  * 用 Annotated 存成类型别名，多处复用

运行：
  uv run fastapi dev tutorial/13_dependencies.py

试着访问：
  * GET http://127.0.0.1:8000/items/?skip=5&limit=20  -> commons 来自依赖
  * GET http://127.0.0.1:8000/users/                  -> 同一个依赖，不同接口
  * 看 /docs：依赖的参数也会显示在接口文档里
"""

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


# ---------- 1. 定义一个依赖（普通函数） ----------
# 它可以声明任何路径操作函数能声明的参数
async def common_parameters(
    q: str | None = None,
    skip: int = 0,
    limit: int = 100,
):
    return {"q": q, "skip": skip, "limit": limit}


# ---------- 2. 用 Annotated + Depends 声明依赖 ----------
# Depends(common_parameters)：传函数引用，不调用
@app.get("/items/")
async def read_items(commons: Annotated[dict, Depends(common_parameters)]):
    return commons


@app.get("/users/")
async def read_users(commons: Annotated[dict, Depends(common_parameters)]):
    return commons


# ---------- 3. 用类型别名复用依赖（推荐） ----------
# 存成变量，避免每次都写一长串。类型信息保留，编辑器补全不受影响
CommonParams = Annotated[dict, Depends(common_parameters)]


@app.get("/orders/")
async def read_orders(commons: CommonParams):
    return {"orders": [], **commons}


# ---------- 4. 依赖返回类型 + 嵌套依赖 ----------
class TokenHolder:
    """一个简单的类依赖：依赖也可以是可调用对象（如类）"""

    def __init__(self, token: str):
        self.token = token


def get_token(q: str | None = None) -> TokenHolder:
    """第一个依赖：提供 token"""
    return TokenHolder(token=f"token-for-{q}")


def verify_token(holder: Annotated[TokenHolder, Depends(get_token)]):
    """第二个依赖：依赖第一个依赖（嵌套依赖）"""
    if not holder.token:
        raise HTTPException(status_code=400, detail="no token")
    return holder.token


@app.get("/protected/")
async def read_protected(
    commons: CommonParams,
    token: Annotated[str, Depends(verify_token)],
):
    # token 是第二个依赖 verify_token 的返回值（嵌套依赖自动串联）
    return {"token": token, **commons}
