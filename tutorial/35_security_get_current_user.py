"""
第 35 章 · Security - Get Current User（获取当前用户）

官方文档: https://fastapi.tiangolo.com/tutorial/security/get-current-user/

概念：上一章学会了 OAuth2PasswordBearer（拿到 token），这一章把
"token -> 用户"这个依赖串起来：
  * 用 OAuth2PasswordBearer 声明 token 参数
  * 写一个 get_current_user 依赖：接收 token，查用户，抛 401
  * 接口里注入 current_user，就能安全地拿到登录用户
  * token 这里还是"伪造"的（fake_decode_token），
    下一章会做成真正的用户名/密码登录

运行：
  uv run fastapi dev tutorial/35_security_get_current_user.py

试着访问 http://127.0.0.1:8000/docs：
  * Authorize 按钮 -> 随便填一个 token（比如 "johndoe"）-> 锁上
  * 然后请求 /users/me/ 就能成功
  * 不填 token 直接请求 -> 401
"""

from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

app = FastAPI()

# tokenUrl 指向登录接口（本示例没有实现，仅用于文档提示）
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


def fake_decode_token(token: str) -> User:
    # 这里只是演示：假设 token 里存的就是用户名
    return User(
        username=token,
        email=f"{token}@example.com",
        full_name="John Doe",
        disabled=False,
    )


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    # 依赖：把 token 转成 User，失败就抛 401（附上 WWW-Authenticate 头）
    user = fake_decode_token(token)
    return user


@app.get("/users/me")
async def read_users_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user
