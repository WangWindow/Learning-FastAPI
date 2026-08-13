"""
第 18 章 · Extra Models（额外模型）

官方文档: https://fastapi.tiangolo.com/tutorial/extra-models/

概念：不同接口返回的数据形状往往不一样，比如：
  * 输入模型（UserIn）：客户端提交时包含 password
  * 输出模型（UserOut）：返回给客户端时不包含 password
  * 数据库模型（UserInDB）：内部存储，包含哈希后的密码

做法：
  * 模型继承：UserIn / UserOut 都继承 UserBase，复用公共字段
  * model_dump()：把模型转成 dict，再用 ** 展开传给另一个模型构造
  * Union 返回类型：@app.post("/users/", response_model=UserOut) 返回类型是
    UserOut，FastAPI 会按它过滤字段（不会把 password 泄露出去！）
  * 返回 list[模型] / dict[str, 模型]：声明批量接口的返回结构

运行：
  uv run fastapi dev tutorial/18_extra_models.py

试着访问：
  * POST http://127.0.0.1:8000/users/
    发送 {"email": "user@example.com", "password": "secret123"}
    响应里没有 password！只有 email 和 id（证明 UserOut 过滤生效）
  * POST http://127.0.0.1:8000/users/in_db
    发送 {"email": "u@e.com", "password": "plain"} -> 返回带哈希 password 的 UserInDB
  * POST http://127.0.0.1:8000/users/me -> 返回 UserBase（无 password 字段）
  * POST http://127.0.0.1:8000/users/list  -> 返回 UserOut 列表
  * POST http://127.0.0.1:8000/users/dict  -> 返回 dict[str, UserOut]
"""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


# ---------- 公共基类：所有用户模型共有的字段 ----------
class UserBase(BaseModel):
    email: EmailStr
    username: str


# 输入模型：客户端提交，包含明文密码
class UserIn(UserBase):
    password: str


# 输出模型：返回给客户端，没有密码字段
class UserOut(UserBase):
    pass


# 数据库模型：内部用，密码是哈希后的
class UserInDB(UserBase):
    hashed_password: str


def fake_hash_password(password: str) -> str:
    return "notreallyhashed_" + password


def fake_save_user(user_in: UserIn) -> UserInDB:
    # model_dump() 转成 dict，排掉未设置的字段，再展开构造 UserInDB
    hashed_password = fake_hash_password(user_in.password)
    user_dict = user_in.model_dump(exclude={"password"})
    user_in_db = UserInDB(**user_dict, hashed_password=hashed_password)
    return user_in_db


# 1. 响应模型过滤：即使函数返回 UserInDB，也只会返回 UserOut 的字段
@app.post("/users/", response_model=UserOut)
async def create_user(user_in: UserIn):
    user_saved = fake_save_user(user_in)
    return user_saved


@app.post("/users/in_db", response_model=UserInDB)
async def create_user_db(user_in: UserIn):
    user_saved = fake_save_user(user_in)
    return user_saved


@app.post("/users/me", response_model=UserBase)
async def read_me():
    return UserBase(
        email="me@example.com",
        username="me",
    )


# 2. 返回模型列表：每个元素都会按 UserOut 过滤
@app.post("/users/list", response_model=list[UserOut])
async def read_users():
    users = [
        fake_save_user(UserIn(email=f"user{i}@e.com", username=f"u{i}", password=f"p{i}"))
        for i in range(3)
    ]
    return users


# 3. Union 响应模型：实际值类型决定用哪个模型序列化
@app.get("/users/union/{which}", response_model=UserInDB | UserOut)
async def read_union(which: Literal["in", "out"]):
    if which == "in":
        return fake_save_user(
            UserIn(email="x@e.com", username="x", password="secret")
        )
    return UserOut(email="y@e.com", username="y")


# 4. dict 响应模型：值是 UserOut
@app.post("/users/dict", response_model=dict[str, UserOut])
async def read_users_dict():
    return {
        "a": UserOut(email="a@e.com", username="a"),
        "b": UserOut(email="b@e.com", username="b"),
    }
