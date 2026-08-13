"""
第 7 章 · Body 多参数（Body - Multiple Parameters）

官方文档: https://fastapi.tiangolo.com/tutorial/body-multiple-params/

概念：
  * 一个请求只能有一个 body，但可以声明多个 Pydantic 模型参数
  * 声明多个 body 参数时，FastAPI 会用参数名作为 JSON 的 key 来嵌套
  * 单一类型（int/str/...）默认被当作查询参数；想放进 body 要用 Body()
  * Body(embed=True) 让单个模型参数也嵌套在 key 下

运行：
  uv run fastapi dev tutorial/07_body_multiple.py

试着发送（POST /items/）：
  curl -X POST http://127.0.0.1:8000/items/ \
    -H "Content-Type: application/json" \
    -d '{"item": {"name": "Foo", "price": 42.0}, "user": {"username": "dave", "full_name": "Dave Grohl"}}'

  * 注意：现在 body 是 {"item": {...}, "user": {...}}，两个模型各占一个 key

试着发送（POST /items/importance/）：
  -d '{"item": {...}, "user": {...}, "importance": 5}'   -> importance 是 body 里的单值

试着发送（POST /items/embed/）：
  -d '{"item": {"name": "Foo", "price": 42.0}}'  -> 因为 embed=True，必须包在 "item" 下
"""

from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


class User(BaseModel):
    username: str
    full_name: str | None = None


# ---------- 1. 多个 body 参数 ----------
# 两个 Pydantic 模型 -> 每个模型对应 body 里的一个 key
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item, user: User):
    return {"item_id": item_id, "item": item, "user": user}


# ---------- 2. 单一值放进 body 用 Body() ----------
# importance 是 int（单一类型），默认会被当作查询参数
# 用 Annotated[int, Body()] 告诉 FastAPI：它是 body 里的一个 key
@app.put("/items/{item_id}/importance")
async def update_importance(
    item_id: int,
    item: Item,
    user: User,
    importance: Annotated[int, Body()],
):
    return {"item_id": item_id, "item": item, "user": user, "importance": importance}


# ---------- 3. embed=True：单个 body 参数也嵌套 ----------
# 只有一个 Item 模型参数时默认直接接收 {"name":..., "price":...}
# embed=True 后要求包一层：{"item": {"name":..., "price":...}}
@app.put("/items/{item_id}/embed")
async def update_embed(
    item_id: int,
    item: Annotated[Item, Body(embed=True)],
):
    return {"item_id": item_id, "item": item}


# ---------- 4. body 参数可选（默认 None） ----------
@app.put("/items/{item_id}/optional")
async def update_optional(
    item_id: int,
    item: Item | None = None,
):
    if item is None:
        return {"item_id": item_id, "message": "没有收到 body"}
    return {"item_id": item_id, "item": item}
