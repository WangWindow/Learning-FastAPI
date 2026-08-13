"""
第 3 章 · Query Parameters（查询参数）

官方文档: https://fastapi.tiangolo.com/tutorial/query-params/

概念：函数参数里"不是路径参数"的其他参数，会被自动当作查询参数（query）。
查询参数就是 URL 里 ? 后面的 key=value，用 & 分隔。
  /items/?skip=0&limit=10   ->  query 参数是 skip=0 和 limit=10

FastAPI 会像处理路径参数一样处理查询参数：类型转换、校验、文档。

运行：
  uv run fastapi dev tutorial/03_query_params.py

试着访问：
  * http://127.0.0.1:8000/items/            -> skip=0, limit=10（默认值）
  * http://127.0.0.1:8000/items/?skip=20    -> skip=20, limit=10
  * http://127.0.0.1:8000/items/foo?short=1      -> short=True
  * http://127.0.0.1:8000/items/foo?short=yes    -> short=True（bool 转换）
  * http://127.0.0.1:8000/items/foo-item         -> 422！needy 是必填查询参数
  * http://127.0.0.1:8000/items/foo-item?needy=sooooneedy -> 成功
"""

from fastapi import FastAPI

app = FastAPI()


# ---------- 1. 默认值 ----------
# skip 默认 0，limit 默认 10。URL 里没传就用默认值
@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


# ---------- 2. 可选参数（默认 None）----------
# q 是可选的，默认是 None。用 str | None 提示编辑器
# 注意：FastAPI 判断"是否必填"看的是"有没有默认值"，不是类型注解
@app.get("/items/{item_id}")
async def read_item(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}


# ---------- 3. bool 类型转换 ----------
# FastAPI 认识 1/True/true/on/yes（各种大小写）都会转成 True
@app.get("/flags/{item_id}")
async def read_flag(item_id: str, short: bool = False):
    return {"item_id": item_id, "short": short}


# ---------- 4. 必填查询参数 ----------
# 不写默认值 -> 必填。不传会返回 422 错误，指明缺少哪个字段
@app.get("/needy/{item_id}")
async def read_needy(item_id: str, needy: str):
    return {"item_id": item_id, "needy": needy}


# ---------- 5. 混合：必填 + 有默认 + 可选 ----------
@app.get("/mixed/{item_id}")
async def read_mixed(
    item_id: str,
    needy: str,              # 必填
    skip: int = 0,           # 有默认值
    limit: int | None = None,  # 可选
):
    return {"item_id": item_id, "needy": needy, "skip": skip, "limit": limit}
