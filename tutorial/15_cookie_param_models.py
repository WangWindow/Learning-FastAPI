"""
第 15 章 · Cookie Parameter Models（Cookie 参数模型）

官方文档: https://fastapi.tiangolo.com/tutorial/cookie-param-models/

概念：和"查询参数模型"一样，一组相关的 Cookie 也可以放进一个
Pydantic 模型里，用 Annotated[Model, Cookie()] 声明。
  * FastAPI 会从请求的 Cookie 里提取每个字段
  * 用 model_config = ConfigDict(extra="forbid") 可以拒绝未声明的 Cookie
  * （自 FastAPI 0.115.0 起支持）

运行：
  uv run fastapi dev tutorial/15_cookie_param_models.py

试着访问：
  curl http://127.0.0.1:8000/items/ -H "Cookie: session_id=abc; ads_id=xyz"
  curl http://127.0.0.1:8000/items/            -> 默认值 session_id=""
  curl http://127.0.0.1:8000/items/ -H "Cookie: extra_cookie=1"  -> 422！
"""

from typing import Annotated

from fastapi import Cookie, FastAPI
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()


class Cookies(BaseModel):
    # 声明相关的 Cookie 字段，都可选并带默认值
    session_id: str = Field(default="", examples=["b8f2f2f2"])
    ads_id: str | None = Field(default=None, examples=["c4d3e3"])


@app.get("/items/")
async def read_items(cookies: Annotated[Cookies, Cookie()]):
    return cookies


class StrictCookies(BaseModel):
    # 禁止未声明的 Cookie
    model_config = ConfigDict(extra="forbid")

    session_id: str = Field(default="", examples=["b8f2f2f2"])
    ads_id: str | None = Field(default=None, examples=["c4d3e3"])


@app.get("/items/strict")
async def read_items_strict(cookies: Annotated[StrictCookies, Cookie()]):
    return cookies
