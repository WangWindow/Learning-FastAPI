"""
第 4 章 · Request Body（请求体）

官方文档: https://fastapi.tiangolo.com/tutorial/body/

概念：客户端向 API 发送的数据叫"请求体"（request body），
API 返回给客户端的数据叫"响应体"（response body）。
用 Pydantic 的 BaseModel 声明请求体，就能得到：类型转换、校验、文档、编辑器支持。

运行：
  uv run fastapi dev tutorial/04_request_body.py

在 /docs 里点开 POST /items/，你会看到自动生成的请求体 JSON Schema，还能直接"Try it out"。

用 curl 手动测试：
  curl -X POST http://127.0.0.1:8000/items/ \
    -H "Content-Type: application/json" \
    -d '{"name": "Foo", "description": "An optional desc", "price": 45.2, "tax": 3.5}'

试着发送：
  * {"name": "Foo", "price": 45.2}          -> 成功（description/tax 可选）
  * {"name": "Foo"}                          -> 422！price 是必填
  * {"name": "Foo", "price": "not-a-number"} -> 422！price 必须是数字
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# 用 BaseModel 声明数据模型
# 有默认值 -> 非必填；没有默认值 -> 必填；默认 None -> 可选
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


# ---------- 1. 只有 body ----------
@app.post("/items/")
async def create_item(item: Item):
    # 直接用对象属性访问，编辑器有补全和类型检查
    item_dict = item.model_dump()
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


# ---------- 2. body + 路径参数 ----------
# FastAPI 根据类型判断：Item 是 Pydantic 模型 -> 从 body 取
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id, **item.model_dump()}


# ---------- 3. body + 路径 + 查询 三者混合 ----------
# 判断规则：
#   * 在路径里声明过 -> 路径参数
#   * 单一类型 (int/str/...) -> 查询参数
#   * Pydantic 模型 -> 请求体
# q 是可选的，因为默认值 = None（注意：是默认值决定必填，不是类型注解）
@app.post("/items/{item_id}/mixed")
async def create_mixed(
    item_id: int,
    item: Item,
    q: str | None = None,
):
    result = {"item_id": item_id, **item.model_dump()}
    if q:
        result.update({"q": q})
    return result
