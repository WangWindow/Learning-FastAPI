"""
第 5 章 · Query 字符串校验（Query Parameters and String Validations）

官方文档: https://fastapi.tiangolo.com/tutorial/query-params-str-validations/

概念：用 Annotated + Query() 给查询参数加额外的校验和元数据。
  Annotated[类型, Query(...)] 把"类型"和"额外信息"包在一起，是官方推荐的新写法。

Query 常用参数：
  max_length / min_length : 字符串长度限制
  pattern                  : 正则表达式
  title / description      : 文档里的说明
  deprecated=True          : 标记为已弃用
  alias                    : 改查询参数名

运行：
  uv run fastapi dev tutorial/05_query_validations.py

试着访问：
  * http://127.0.0.1:8000/items/?q=123456789012345678901234567890123456789012345678901
      -> 422！超过 50 个字符
  * http://127.0.0.1:8000/items/?q=short        -> 422！太短（min_length=3 的接口）
  * http://127.0.0.1:8000/items/?q=fixedquery   -> 匹配 pattern 才通过
  * http://127.0.0.1:8000/items/?q=other        -> 422！不符合正则
  * http://127.0.0.1:8000/items/?q=ok&item-query=hello  -> alias 版
"""

from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


# ---------- 1. 长度限制 ----------
# q 可选（默认 None），但如果提供了，长度不能超过 50
@app.get("/items/")
async def read_items(
    q: Annotated[str | None, Query(max_length=50)] = None,
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


# ---------- 2. 多个校验：min_length + max_length + pattern ----------
# pattern 用正则：^ 开头、fixedquery、$ 结尾，所以只接受精确的 "fixedquery"
@app.get("/items/strict")
async def read_strict(
    q: Annotated[
        str | None,
        Query(min_length=3, max_length=50, pattern="^fixedquery$"),
    ] = None,
):
    return {"q": q}


# ---------- 3. 默认值 + 元数据 + 弃用标记 ----------
# 注意：Annotated 里不能写 Query(default=...)，
# 默认值必须用 `=` 写在函数参数上（否则 FastAPI 直接报错）
@app.get("/items/legacy")
async def read_legacy(
    q: Annotated[
        str,
        Query(
            min_length=3,
            max_length=50,
            title="Query string",
            description="这是接口文档里会显示的一段说明",
            deprecated=True,
        ),
    ] = "rick",
):
    return {"q": q}


# ---------- 4. alias 别名 ----------
# 函数参数叫 item_query，但 URL 里要用 item-query（alias）
@app.get("/items/aliased")
async def read_aliased(
    item_query: Annotated[str | None, Query(alias="item-query")] = None,
):
    return {"item_query": item_query}
