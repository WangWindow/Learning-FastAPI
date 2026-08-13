"""
第 45 章 · Metadata and Docs URLs（元数据与文档地址）

官方文档: https://fastapi.tiangolo.com/tutorial/metadata/

概念：给整个应用配置元数据，Swagger UI（/docs）会展示这些信息：
  * title：应用标题
  * summary / description：简介（支持 markdown）
  * version：版本号
  * contact：维护者联系方式（name / url / email）
  * license_info：开源协议
  * openapi_tags：给每个标签写说明，/docs 里显示
  * 还能改文档地址：openapi_url / docs_url / redoc_url

运行：
  uv run fastapi dev tutorial/45_metadata.py

试着访问：
  * http://127.0.0.1:8000/docs    -> 看到标题、描述、联系人、协议、标签说明
  * http://127.0.0.1:8000/openapi.json -> 原始的 OpenAPI 定义
"""

from fastapi import FastAPI, status

description = """
我的学习项目 🚀

这是一个用来学习 FastAPI 的演示应用。

## 功能

* **商品**：增删改查示例
* **用户**：用户管理
"""

tags_metadata = [
    {
        "name": "items",
        "description": "商品相关操作。支持 **增删改查**。",
    },
    {
        "name": "users",
        "description": "用户相关操作。",
    },
]

app = FastAPI(
    title="FastAPI 学习项目",
    summary="用 FastAPI 写的一个学习用 API",
    description=description,
    version="0.1.0",
    terms_of_service="http://example.com/terms/",
    contact={
        "name": "学习者",
        "url": "http://example.com/contact",
        "email": "me@example.com",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
    openapi_tags=tags_metadata,
)


@app.get("/items/", tags=["items"], status_code=status.HTTP_200_OK)
async def read_items():
    return [{"name": "Foo"}]


@app.get("/users/", tags=["users"])
async def read_users():
    return [{"username": "alice"}]
