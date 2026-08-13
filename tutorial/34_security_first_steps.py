"""
第 34 章 · Security - First Steps（安全入门：OAuth2 密码流第一步）

官方文档: https://fastapi.tiangolo.com/tutorial/security/first-steps/

概念：先认识 OAuth2PasswordBearer —— 这是"获取 token"机制的第一步。
  * OAuth2PasswordBearer(tokenUrl="token") 告诉 FastAPI：
    受保护接口的 token 来自 Authorization 头的 Bearer 部分
    （"Bearer <token>" 格式）
  * 把它作为依赖注入后，FastAPI 会自动从请求头提取 token 字符串
  * 客户端流程：
      1. 先登录拿到一个 token（后面章节实现登录接口）
      2. 之后每次请求带 Authorization: Bearer <token>
  * 注意：这一章还不会"真正校验" token，只是学会"提取 token"
    完整的登录 / 校验在后续章节（35/36/37）

运行：
  uv run fastapi dev tutorial/34_security_first_steps.py

试着访问：
  curl http://127.0.0.1:8000/items/  -> 422！缺少 token
  curl http://127.0.0.1:8000/items/ \
    -H "Authorization: Bearer my-test-token" -> 返回你带的 token
  打开 http://127.0.0.1:8000/docs：
    右上角 Authorize -> 随便填一个 token -> 锁上后即可请求
"""

from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

# tokenUrl 指向"登录接口"（本章还没实现，仅用于文档提示）
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/items/")
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
    # token 会被自动从 Authorization 头里提取出来
    return {"token": token}
