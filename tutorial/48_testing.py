"""
第 16 章 · Testing（测试）

官方文档: https://fastapi.tiangolo.com/tutorial/testing/

概念：用 Starlette 的 TestClient 直接测试 FastAPI 应用，不需要真的启动服务器。
  * 用 pytest 运行测试
  * TestClient 基于 httpx，支持上下文管理器

运行方式（先安装 pytest）：
  uv add --dev pytest
  uv run pytest tutorial/16_testing.py -v

注意：章节文件名以数字开头，不是合法模块名，所以用 importlib 动态加载。
"""

import importlib.util
from pathlib import Path

from fastapi.testclient import TestClient

TUTORIAL_DIR = Path(__file__).parent


def load_module(name: str):
    """从 tutorial/ 目录按文件名加载模块（文件名以数字开头，无法直接 import）"""
    path = TUTORIAL_DIR / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------- 第 1 章：First Steps ----------
first_steps = load_module("01_first_steps")
client = TestClient(first_steps.app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_echo_post():
    response = client.post("/echo")
    assert response.status_code == 200
    assert response.json() == {"method": "POST", "path": "/echo"}


# ---------- 第 2 章：Path Parameters ----------
path_params = load_module("02_path_params")
path_client = TestClient(path_params.app)


def test_path_param_int_conversion():
    response = path_client.get("/items/3")
    assert response.status_code == 200
    # 关键：返回的是数字 3，不是字符串 "3"（类型转换）
    assert response.json() == {"item_id": 3}


def test_path_param_invalid():
    response = path_client.get("/items/foo")
    assert response.status_code == 422


def test_enum_param():
    response = path_client.get("/models/alexnet")
    assert response.status_code == 200
    assert response.json()["model_name"] == "alexnet"


def test_enum_param_invalid():
    response = path_client.get("/models/gpt")  # 不在 Enum 里
    assert response.status_code == 422
