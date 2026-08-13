"""
第 27 章 · Body - Updates（请求体更新：PUT / PATCH）

官方文档: https://fastapi.tiangolo.com/tutorial/body-updates/

概念：更新数据通常两种方式：
  * PUT：全量更新 —— 客户端必须提交完整的资源（漏掉的字段会恢复默认/被覆盖）
  * PATCH：部分更新 —— 客户端只提交要改的字段

两个关键点：
  1. model_dump(exclude_unset=True)：只返回客户端显式提交过的字段
     （否则未提交的字段会被默认值覆盖，破坏 PATCH 语义）
  2. model_copy(update={...})：基于原对象拷贝一份并更新部分字段

运行：
  uv run fastapi dev tutorial/27_body_updates.py

试着访问：
  * PUT http://127.0.0.1:8000/items/1
    发送 {"name": "Updated", "price": 30.0, "is_offer": true}
  * PATCH http://127.0.0.1:8000/items/1
    只发送 {"price": 9.99}  -> 只改价格，其他字段保留
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    tax: float = 10.5
    tags: list[str] = []


items = {
    "1": Item(name="Foo", price=50.2),
    "2": Item(name="Bar", description="the bartenders", price=62.0),
}


# PUT：全量更新，用 item 直接替换
@app.put("/items/{item_id}")
async def update_item(item_id: str, item: Item):
    items[item_id] = item
    return items[item_id]


# PATCH：部分更新，exclude_unset 只取客户端真正提交的字段
@app.patch("/items/{item_id}")
async def patch_item(item_id: str, item: Item):
    stored_item = items[item_id]
    # 只拿到客户端显式提交的字段（用户没传的不算）
    update_data = item.model_dump(exclude_unset=True)
    # 拷贝一份，把变更合入，不破坏原对象
    updated = stored_item.model_copy(update=update_data)
    items[item_id] = updated
    return updated
