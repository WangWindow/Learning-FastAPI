"""
第 21 章 · Form Models（表单模型）

官方文档: https://fastapi.tiangolo.com/tutorial/request-form-models/

概念：和请求体模型类似，多个表单字段可以放进一个 Pydantic 模型，
用 Annotated[Model, Form()] 声明。
  * 用模型声明表单字段，校验逻辑集中在模型里，可复用
  * 注意：模型字段的默认值仍然生效；用 Field 加校验
  * 需要 python-multipart：
      uv add python-multipart
  * （自 FastAPI 0.115.0 起支持）

运行：
  uv run fastapi dev tutorial/21_form_models.py

试着访问：
  curl -X POST http://127.0.0.1:8000/login/ \
    -d "username=alice&password=secret123&email=alice%40example.com"
  curl -X POST http://127.0.0.1:8000/login/ \
    -d "username=alice&password=short&email=bad"   -> 422！校验失败
"""

from typing import Annotated

from fastapi import FastAPI, Form
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()


class LoginForm(BaseModel):
    # 表单字段模型：字段校验、默认值、类型转换都在这
    username: str = Field(min_length=3)
    password: str = Field(min_length=8)
    email: EmailStr | None = None


@app.post("/login/")
async def login(form: Annotated[LoginForm, Form()]):
    return {"username": form.username, "email": form.email}
