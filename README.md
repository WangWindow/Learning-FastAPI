# FastAPI 官方教程的**交互式学习仓库**：每一章对应一个可独立运行、带中文讲解和实验清单的 Python 文件

## 快速开始

```bash
uv sync          # 安装依赖（fastapi、pytest 等）
uv run fastapi dev tutorial/01_first_steps.py
```

打开 `http://127.0.0.1:8000` 看接口返回，`http://127.0.0.1:8000/docs` 看 Swagger 文档。

## 目录结构

```txt
tutorial/          # 49 个章节（按官方文档顺序编号）
  bigger_apps/     # 第 41 章：多文件项目示例
  dist/ static/    # 第 46/47 章的前端与静态资源
main.py            # 项目入口示例
```

## 常用命令

```bash
uv run ruff check tutorial/   # 代码检查（ruff）
uv run ty check tutorial/     # 类型检查（ty）
uv run pytest tutorial/48_testing.py -v   # 运行测试示例
```

## 学习指引

详细章节列表与运行说明见 [tutorial/README.md](tutorial/README.md)，官方文档：<https://fastapi.tiangolo.com/tutorial/>
