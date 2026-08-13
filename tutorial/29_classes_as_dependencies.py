"""
第 29 章 · Classes as Dependencies（类作为依赖）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/classes-as-dependencies/

概念：依赖不一定是函数，也可以是一个类的实例！
FastAPI 会：
  1. 检查类本身（而非类的实例）有没有 __init__
  2. 如果有，则类的参数（如 q、skip、limit）会像查询参数一样被解析
  3. 实例化后把对象本身注入给接口

两种写法：
  * Depends(CommonQueryParams)：显式传类
  * Annotated[CommonQueryParams, Depends()]：类型注解 + 空 Depends()
    （更推荐，Depends 从类型注解自动推断类）

运行：
  uv run fastapi dev tutorial/29_classes_as_dependencies.py

试着访问：
  curl "http://127.0.0.1:8000/items/?q=hello&skip=5&limit=10"
"""

from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI()


# 类依赖：__init__ 里的参数会被当作查询参数解析
class CommonQueryParams:
    def __init__(self, q: str | None = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit


# 写法 1：显式传类
@app.get("/items/old/")
async def read_items_old(commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]):
    return {"q": commons.q, "skip": commons.skip, "limit": commons.limit}


# 写法 2：类型注解 + 空 Depends()（推荐）
@app.get("/items/")
async def read_items(commons: Annotated[CommonQueryParams, Depends()]):
    return {"q": commons.q, "skip": commons.skip, "limit": commons.limit}
