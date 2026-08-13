"""
第 6 章 · Path 数字校验（Path Parameters and Numeric Validations）

官方文档: https://fastapi.tiangolo.com/tutorial/path-params-numeric-validations/

概念：和 Query 一样，用 Annotated + Path() 给路径参数加校验和元数据。
数字校验参数：
  gt : greater than（大于）
  ge : greater than or equal（大于等于）
  lt : less than（小于）
  le : less than or equal（小于等于）

注意：
  * 路径参数永远是必填的（它必须出现在 URL 里），设置默认值也没用
  * Query / Path / Body 都是 Param 的子类，所以参数是通用的

运行：
  uv run fastapi dev tutorial/06_path_validations.py

试着访问：
  * http://127.0.0.1:8000/items/0        -> 422！item_id 必须 >= 1
  * http://127.0.0.1:8000/items/1        -> 成功
  * http://127.0.0.1:8000/items/1000     -> 422！item_id 必须 <= 1000（le=1000 的接口）
  * http://127.0.0.1:8000/items/2        -> 成功
  * http://127.0.0.1:8000/floats/0.0     -> 422！必须是 > 0
  * http://127.0.0.1:8000/floats/0.5     -> 成功（0.5 > 0 满足 gt=0）
"""

from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()


# ---------- 1. 数字约束 + 元数据 ----------
# ge=1: 必须 >= 1。title 会显示在文档里
@app.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[int, Path(title="The ID of the item to get", ge=1)],
):
    return {"item_id": item_id}


# ---------- 2. ge + le 组合 ----------
@app.get("/items/{item_id}/detail")
async def read_detail(
    item_id: Annotated[int, Path(ge=1, le=1000)],
    q: Annotated[str | None, Query(alias="item-query")] = None,
):
    return {"item_id": item_id, "q": q}


# ---------- 3. float 数字约束 ----------
# gt=0: 必须 > 0，0 和 0.0 都不行；lt=10: 必须 < 10
# 这就是 gt 比 ge 有用的地方：可以要求 0 < x < 10 这种"不含端点"的范围
@app.get("/floats/{value}")
async def read_float(
    value: Annotated[float, Path(gt=0, lt=10)],
):
    return {"value": value}


# ---------- 4. 同时声明多个参数 ----------
# 用 Annotated 后，参数顺序无所谓（没有默认值在前的 Python 语法限制）
@app.get("/combos/{item_id}")
async def read_combo(
    q: str,
    item_id: Annotated[int, Path(ge=0, le=1000)],
    size: Annotated[float, Path(gt=0, le=10.5)],
):
    return {"item_id": item_id, "q": q, "size": size}
