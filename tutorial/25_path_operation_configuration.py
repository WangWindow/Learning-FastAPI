"""
第 25 章 · Path Operation Configuration（路径操作配置）

官方文档: https://fastapi.tiangolo.com/tutorial/path-operation-configuration/

概念：给每个接口（路径操作）配置元数据，让它出现在文档里、更清晰：
  * status_code：默认响应状态码（如 201 Created）
  * tags：打标签，/docs 里按标签分组
  * summary / description：接口摘要和详细描述
  * 函数 docstring 也会被当作 description（支持 markdown）
  * response_description：响应说明
  * deprecated：标记为弃用，/docs 里显示删除线

运行：
  uv run fastapi dev tutorial/25_path_operation_configuration.py

试着访问 http://127.0.0.1:8000/docs：
  * 看每个接口的标签、摘要、说明、状态码、以及 deprecated 的删除线样式
"""

from enum import IntEnum
from typing import Annotated

from fastapi import FastAPI, Path, status

app = FastAPI()


class Tags(IntEnum):
    items = 1
    users = 2


# 1. tags 用字符串列表
@app.get("/items/", tags=["items"])
async def read_items():
    return [{"name": "Foo"}]


# 2. tags 用 IntEnum 枚举
@app.get("/users/", tags=[Tags.users])
async def read_users():
    return [{"name": "Alice"}]


# 3. summary + description + docstring + response_description
@app.post(
    "/items/",
    response_model=dict,
    summary="创建商品",
    response_description="创建成功的商品",
)
async def create_item(item: dict):
    """
    在数据库中创建一件商品。

    这个多行 docstring 会被当作接口的 **description**，
    支持 markdown 语法。

    - 参数 item: 商品数据
    - 返回: 创建好的商品
    """
    return item


# 4. status_code：创建资源返回 201
@app.post("/items/status", status_code=status.HTTP_201_CREATED, tags=["items"])
async def create_item_status(item: dict):
    return item


# 5. deprecated：弃用的接口
@app.get("/elements/", tags=["items"], deprecated=True)
async def read_elements():
    return [{"item_id": "Foo"}]


# 6. summary 会覆盖函数名，这里演示 Path 校验
@app.get("/items/{item_id}", tags=["items"])
async def read_item(
    item_id: Annotated[int, Path(title="商品 ID", gt=0, le=1000)],
):
    return {"item_id": item_id}
