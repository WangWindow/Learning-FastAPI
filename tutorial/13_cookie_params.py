"""
第 13 章 · Cookie Parameters（Cookie 参数）

官方文档: https://fastapi.tiangolo.com/tutorial/cookie-params/

概念：Cookie 和 Query/Path 一样可以声明参数，但要显式用 Cookie()，
否则参数会被当成查询参数。

  * Cookie 是 Query 的"姊妹"类，都继承自共同的 Param 基类
  * 支持默认值、校验、元数据（和 Query 一样）
  * 注意：浏览器里的 JS 默认不能直接操作 Cookie，
    所以在 /docs 里即使填写了 Cookie 也不会被发送（会看到报错）

运行：
  uv run fastapi dev tutorial/13_cookie_params.py

试着访问：
  curl http://127.0.0.1:8000/items/ -H "Cookie: ads_id=abc123"
  curl http://127.0.0.1:8000/items/            -> 默认值 session=guest
  curl http://127.0.0.1:8000/items/?ads_id=xx  -> ads_id 不会从 query 读取！
"""

from typing import Annotated

from fastapi import Cookie, FastAPI

app = FastAPI()


@app.get("/items/")
async def read_items(
    # 声明 Cookie 参数：ads_id 可选，来自请求的 Cookie 头
    ads_id: Annotated[str | None, Cookie()] = None,
    session: Annotated[str, Cookie()] = "guest",
):
    return {"ads_id": ads_id, "session": session}
