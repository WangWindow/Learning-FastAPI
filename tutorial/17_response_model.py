"""
第 10 章 · Response Model（响应模型）

官方文档: https://fastapi.tiangolo.com/tutorial/response-model/

概念：给路径操作函数加"返回类型注解"，FastAPI 会用它对响应做：
  * 校验：返回数据不符合类型 -> 服务器错误（说明你自己的代码写错了）
  * 过滤：只输出返回类型里声明的字段（安全！可以隐藏密码等敏感字段）
  * 序列化：用 Rust 写的 Pydantic 序列化，很快
  * 文档：/docs 里生成响应的 JSON Schema

两种写法：
  1. 函数返回类型注解  -> 推荐，编辑器和类型检查工具也能用
  2. response_model 参数（装饰器上）-> 当函数实际返回的类型和公开的 schema 不同时用

运行：
  uv run fastapi dev tutorial/10_response_model.py

试着访问（GET /users/1，然后看 /docs）：
  * 虽然函数返回的是 UserIn（含 password），但响应里被过滤掉了 password！
  * http://127.0.0.1:8000/users/1 -> {"name": "John", "email": "john@example.com"}
"""

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


# 输入模型：包含明文密码（这只是教学示例，真实项目千万别这样存！）
class UserIn(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str | None = None


# 输出模型：不含 password
class UserOut(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


# ---------- 1. 用 response_model 过滤敏感字段 ----------
# 函数返回 UserIn（含密码），但 response_model=UserOut 会把密码过滤掉
# 这种情况下不能只用返回类型注解（UserIn 和 UserOut 类型不同，编辑器会报错）
@app.post("/users/", response_model=UserOut)
async def create_user(user: UserIn):
    return user


# ---------- 2. 用返回类型注解（推荐） ----------
# 返回类型就是公开 schema，编辑器、mypy 都能正确检查
@app.get("/items/me")
async def read_item() -> dict:
    # 返回类型是 dict，所以不会过滤
    return {"name": "Plumbus", "description": "All-purpose home device"}


# ---------- 3. 继承 + 返回类型注解：既过滤又有类型检查 ----------
# BaseUser 是公开基类，UserInDB 继承它并多加 password
# 函数返回 UserInDB，但注解返回 BaseUser -> FastAPI 过滤掉 password
# 编辑器不会报错（UserInDB 是 BaseUser 的子类）
class BaseUser(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


class UserInDB(BaseUser):
    password: str


fake_db = {
    "johndoe": {
        "username": "johndoe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "password": "hidden",
    },
}


@app.get("/users/{username}", response_model=BaseUser)
async def get_user(username: str) -> BaseUser:
    user = fake_db[username]
    return UserInDB(**user)  # 返回的是含 password 的子类，但响应被过滤
