"""
第 2 章 · Path Parameters（路径参数）

官方文档: https://fastapi.tiangolo.com/tutorial/path-params/

概念：路径里用 {变量名} 声明"路径参数"，语法和 Python 的格式化字符串一样。
用标准 Python 类型注解声明类型后，FastAPI 自动给你：
  * 数据转换（parsing）："3" -> 3
  * 数据校验（validation）：传 "foo" 给 int 参数会报 422 错误
  * 自动文档（/docs 里能看到参数类型）
  * 编辑器支持（补全、类型检查）

运行：
  uv run fastapi dev tutorial/02_path_params.py

试着访问：
  * http://127.0.0.1:8000/items/3       -> {"item_id": 3}   (注意是数字 3，不是字符串)
  * http://127.0.0.1:8000/items/foo     -> 422 校验错误（foo 不是 int）
  * http://127.0.0.1:8000/users/me      -> {"user_id": "me"}  固定路径先声明！
  * http://127.0.0.1:8000/users/123     -> {"user_id": 123}
  * http://127.0.0.1:8000/models/alexnet -> {"model_name": "alexnet", ...}
  * http://127.0.0.1:8000/files/home/johndoe/myfile.txt -> 路径里再含路径
"""

from enum import Enum

from fastapi import FastAPI

app = FastAPI()


# ---------- 1. 基本路径参数 + 类型 ----------
# item_id 声明为 int：FastAPI 会把 URL 里的字符串自动转成 int 并校验
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}


# ---------- 2. 顺序很重要！----------
# 固定路径 /users/me 必须写在 /users/{user_id} 前面，
# 否则 /users/me 会被当成 user_id = "me" 匹配到后面的路由
@app.get("/users/me")
async def read_me():
    return {"user_id": "me"}


@app.get("/users/{user_id}")
async def read_user(user_id: int):
    return {"user_id": user_id}


# ---------- 3. 用 Enum 限制可选值 ----------
# 继承 str 和 Enum：文档里能看到可选值列表，传其它值会报错
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name.value, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name.value, "message": "LeCNN all the images"}
    # 返回值自动转成字符串
    return {"model_name": model_name.value, "message": "Have some residuals"}


# ---------- 4. 路径参数里再含路径 ----------
# 用 :path 转换器让 file_path 匹配任意包含 / 的路径
# 注意：带前导斜杠的路径要写成 /files//home/...（两个斜杠）
@app.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}
