"""
第 36 章 · Security - Simple OAuth2（简单 OAuth2 密码登录）

官方文档: https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/

概念：真正实现"用户名/密码"登录流程：
  * OAuth2PasswordRequestForm：FastAPI 内置的表单解析器，
    接收 username + password（application/x-www-form-urlencoded）
  * /token 接口：校验用户名密码，成功就返回 access_token
  * /docs 的 Authorize 按钮会弹出"用户名/密码"登录框，
    登录后自动带上 token 请求
  * get_current_active_user：检查用户是否被禁用

运行：
  uv run fastapi dev tutorial/36_security_simple_oauth2.py

试着访问：
  * curl -X POST http://127.0.0.1:8000/token \
      -d "username=johndoe&password=secret"
    -> 返回 {"access_token": ..., "token_type": "bearer"}
  * curl http://127.0.0.1:8000/users/me \
      -H "Authorization: Bearer johndoe"  -> 返回当前用户
  * curl http://127.0.0.1:8000/users/me \
      -H "Authorization: Bearer alice"    -> 403 用户被禁用
  * 也可以在 /docs 里点 Authorize 用 johndoe/secret 登录后请求
"""

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


# "数据库"：明文密码故意存成哈希形式（fake）
fake_users_db: dict[str, UserInDB] = {
    "johndoe": UserInDB(
        username="johndoe",
        full_name="John Doe",
        email="johndoe@example.com",
        hashed_password="fakehashedsecret",
        disabled=False,
    ),
    "alice": UserInDB(
        username="alice",
        full_name="Alice Wonderson",
        email="alice@example.com",
        hashed_password="fakehashedsecret2",
        disabled=True,
    ),
}


def fake_hash_password(password: str) -> str:
    return "fakehashed" + password


def get_user(db: dict[str, UserInDB], username: str) -> UserInDB | None:
    return db.get(username)


def fake_decode_token(token: str) -> UserInDB | None:
    # 简化演示：token 就是用户名
    return get_user(fake_users_db, token)


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    user = fake_decode_token(token)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    # 禁用用户不能访问
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


@app.post("/token")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    # OAuth2PasswordRequestForm 自动解析表单里的 username/password
    user = get_user(fake_users_db, form_data.username)
    if user is None:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    hashed_password = fake_hash_password(form_data.password)
    if not hashed_password == user.hashed_password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    return {"access_token": user.username, "token_type": "bearer"}


@app.get("/users/me")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return current_user
