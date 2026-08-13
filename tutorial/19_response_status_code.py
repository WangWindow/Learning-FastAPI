"""
第 11 章 · Response Status Code（响应状态码）

官方文档: https://fastapi.tiangolo.com/tutorial/response-status-code/

概念：用 status_code 参数声明接口返回的 HTTP 状态码。
常用状态码：
  200 OK（默认） / 201 Created / 204 No Content（无响应体）
  400 客户端错误 / 404 未找到 / 500 服务器错误
  300-399 重定向

用 fastapi.status 的常量代替魔法数字，编辑器能自动补全：
  from fastapi import status
  status.HTTP_201_CREATED == 201

运行：
  uv run fastapi dev tutorial/11_status_code.py

试着访问：
  * POST http://127.0.0.1:8000/items/   -> 返回 201 Created
  * DELETE http://127.0.0.1:8000/items/x -> 返回 204 No Content（没有响应体）
  * GET http://127.0.0.1:8000/items/x    -> 返回 200
  * 看 /docs：每个接口都会标注状态码

curl 查看状态码： curl -i http://127.0.0.1:8000/items/
"""

from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float


# status_code 是装饰器的参数（不是函数参数！）
# 创建资源 -> 201 Created
@app.post("/items/", status_code=status.HTTP_201_CREATED)
async def create_item(item: Item):
    return item


# 普通读取 -> 200（默认）
@app.get("/items/{item_id}")
async def read_item(item_id: str):
    return {"item_id": item_id}


# 删除 -> 204 No Content（204 不允许有响应体）
@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: str):
    return None  # 204 时返回值不会进入响应体


# 也可以用纯数字（不推荐，用 status 常量更好）
@app.patch("/items/{item_id}", status_code=202)
async def update_item(item_id: str):
    return {"item_id": item_id}
