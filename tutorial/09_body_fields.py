"""
第 8 章 · Body Fields（模型字段校验）

官方文档: https://fastapi.tiangolo.com/tutorial/body-fields/

概念：Query / Path / Body 是给"函数参数"加校验的；
Pydantic 的 Field 是给"模型属性"加校验和元数据的。
  * Field 从 pydantic 导入（注意：不是从 fastapi！）
  * 支持 min_length / max_length / ge / gt / le / lt / pattern / title / description 等

运行：
  uv run fastapi dev tutorial/08_body_fields.py

试着发送（POST /items/）：
  * {"name": "F", "price": -1}            -> 422！name 太短、price 必须 > 0
  * {"name": "Foo", "price": 45.2}        -> 成功
  * {"name": "A very long name over 10", "price": 5.0} -> 422！name 超过 10 字符
"""

from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Item(BaseModel):
    # 默认值是 Field 之外的真实默认值（这里没有默认值 -> 必填）
    name: str = Field(min_length=2, max_length=10)
    description: str | None = Field(
        default=None,
        title="The description of the item",
        max_length=50,
    )
    price: float = Field(gt=0, description="价格必须大于 0")
    tax: float | None = None


# ---------- 1. 纯 Field 校验（推荐写法） ----------
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id, "item": item}


# ---------- 2. 注意：一旦同时声明 Body() 参数，item 会被嵌入 key ----------
# 因为函数里除了 Item 还有 Body() 参数 q，FastAPI 认为有"多个 body 参数"，
# 于是期望 body 是 {"item": {...}, "q": "..."}（与第 7 章行为一致）
@app.put("/items/{item_id}/with-q")
async def update_item_with_q(
    item_id: int,
    item: Item,
    q: Annotated[str | None, Body(min_length=3)] = None,
):
    return {"item_id": item_id, "item": item, "q": q}
