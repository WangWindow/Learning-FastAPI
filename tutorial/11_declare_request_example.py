"""
第 11 章 · Declare Request Example Data（声明请求示例数据）

官方文档: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

概念：给你的 API 声明"示例数据"，Swagger UI（/docs）里会显示出来，
前端/调用方一看就知道该传什么格式。有三种主要方式：

  1. 模型级：model_config 的 json_schema_extra 加 examples
  2. 字段级：Field(examples=[...]) 给单个字段加示例
  3. 参数级：Body(examples=[...]) 给整个 body 加示例
     或 Body(openapi_examples={...}) 在文档 UI 里显示多个可切换的示例

运行：
  uv run fastapi dev tutorial/11_declare_request_example.py

打开 http://127.0.0.1:8000/docs：
  * POST /items/         -> 请求体带 example（橙色 Example Value）
  * POST /items/fields   -> 每个字段都带示例
  * POST /items/multi    -> 右上角可以切换多个示例（browser / mobile / long）
"""

from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


# ---------- 1. 模型级：json_schema_extra ----------
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

    # Pydantic v2 方式：在 JSON Schema 里塞额外信息（这里是 examples）
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ]
        }
    }


@app.post("/items/")
async def create_item(item: Item):
    return item


# ---------- 2. 字段级：Field(examples=[...]) ----------
class ItemFields(BaseModel):
    name: str = Field(examples=["Foo"])
    description: str | None = Field(default=None, examples=["A very nice Item"])
    price: float = Field(examples=[35.4])
    tax: float | None = Field(default=None, examples=[3.2])


@app.post("/items/fields")
async def create_item_fields(item: ItemFields):
    return item


# ---------- 3. 参数级：Body(examples=[...]) 单个示例 ----------
@app.put("/items/{item_id}")
async def update_item(
    item_id: int,
    item: Annotated[
        Item,
        Body(
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ]
        ),
    ],
):
    return {"item_id": item_id, "item": item}


# ---------- 4. openapi_examples：文档里可切换多个示例 ----------
@app.put("/items/{item_id}/multi")
async def update_item_multi(
    item_id: int,
    item: Annotated[
        Item,
        Body(
            openapi_examples={
                "browser": {
                    "summary": "浏览器里的普通数据",
                    "description": "简单的示例，说明这是浏览器前端发的。",
                    "value": {"name": "Foo", "price": 35.4},
                },
                "mobile": {
                    "summary": "移动端数据",
                    "value": {"name": "Bar", "description": "从手机发的", "price": 12.1},
                },
                "long": {
                    "summary": "一个很长很长的描述示例",
                    "value": {
                        "name": "Baz",
                        "description": "多行文本：" * 3,
                        "price": 999.0,
                        "tax": 5.0,
                    },
                },
            }
        ),
    ],
):
    return {"item_id": item_id, "item": item}
