"""
第 30 章 · Sub-dependencies（子依赖 / 依赖的依赖）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/sub-dependencies/

概念：一个依赖可以依赖另一个依赖，形成依赖树。
  * 最底层的函数先执行，结果传给上一层
  * 例：query_extractor 提取 q -> query_or_cookie_extractor 又加了 cookie
    -> 接口同时拿到两者
  * 缓存（use_cache）：默认开启，同一个请求里同一个依赖只执行一次，
    即使被多个地方引用。用 use_cache=False 可以每次都执行

运行：
  uv run fastapi dev tutorial/30_sub_dependencies.py

试着访问：
  curl "http://127.0.0.1:8000/items/?q=hello"
  curl "http://127.0.0.1:8000/items/" -H "Cookie: cookies=choc"
  curl "http://127.0.0.1:8000/items/?q=hello" -H "Cookie: cookies=choc"
"""

from typing import Annotated

from fastapi import Cookie, Depends, FastAPI

app = FastAPI()


# 最底层依赖：只处理查询参数 q
def query_extractor(q: str | None = None):
    return q


# 中层依赖：依赖上面的 query_extractor，再叠加 cookie
def query_or_cookie_extractor(
    q: Annotated[str | None, Depends(query_extractor)],
    last_query: Annotated[str | None, Cookie()] = None,
):
    if not q:
        # 如果没有 q，就用 cookie 里的值
        return last_query
    return q


@app.get("/items/")
async def read_query(
    # 接口只依赖 query_or_cookie_extractor，它内部自动解决了子依赖
    query_or_default: Annotated[str | None, Depends(query_or_cookie_extractor)],
):
    return {"q_or_cookie": query_or_default}
