# FastAPI 教程 · 交互式学习

这个目录对应 [FastAPI 官方教程](https://fastapi.tiangolo.com/tutorial/) 的**全部章节**。
每一章是一个**独立可运行**的 `.py` 文件，你只需要一条命令就能跑起来并观察反馈。

## 如何运行

```bash
# 运行第一章
uv run fastapi dev tutorial/01_first_steps.py
```

- 打开浏览器访问 `http://127.0.0.1:8000` 看 JSON 响应
- 访问 `http://127.0.0.1:8000/docs` 看 Swagger UI 交互文档
- 访问 `http://127.0.0.1:8000/redoc` 看 ReDoc 文档
- 访问 `http://127.0.0.1:8000/openapi.json` 看原始 OpenAPI 定义
- 每次改代码，服务会自动重载（reload）
- 按 `Ctrl+C` 停止服务

> 每个文件里都有 `"""` 注释块，先读注释再运行，运行后用里面的"试着访问"清单做实验。

## 章节列表（与官方文档一一对应）

| 章节 | 文件 | 官方章节 | 核心概念 |
| ------ | ------ | --------- | --------- |
| 01 | [01_first_steps.py](01_first_steps.py) | [First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/) | 最小应用、path operation、自动文档 |
| 02 | [02_path_params.py](02_path_params.py) | [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/) | 路径参数、类型转换/校验、Enum |
| 03 | [03_query_params.py](03_query_params.py) | [Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/) | 查询参数、默认值、bool 转换 |
| 04 | [04_request_body.py](04_request_body.py) | [Request Body](https://fastapi.tiangolo.com/tutorial/body/) | Pydantic 模型、body+path+query |
| 05 | [05_query_string_validations.py](05_query_string_validations.py) | [Query 字符串校验](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/) | `Annotated` + `Query()`、长度/正则 |
| 06 | [06_path_numeric_validations.py](06_path_numeric_validations.py) | [Path 数字校验](https://fastapi.tiangolo.com/tutorial/path-params-numeric-validations/) | `Path()` + `ge/gt/le/lt` |
| 07 | [07_query_param_models.py](07_query_param_models.py) | [Query Parameter Models](https://fastapi.tiangolo.com/tutorial/query-param-models/) | 用 Pydantic 模型声明一组查询参数 |
| 08 | [08_body_multiple_params.py](08_body_multiple_params.py) | [Body - Multiple Parameters](https://fastapi.tiangolo.com/tutorial/body-multiple-params/) | 多 body、`Body()`、`embed=True` |
| 09 | [09_body_fields.py](09_body_fields.py) | [Body - Fields](https://fastapi.tiangolo.com/tutorial/body-fields/) | Pydantic `Field` 校验 |
| 10 | [10_body_nested_models.py](10_body_nested_models.py) | [Body - Nested Models](https://fastapi.tiangolo.com/tutorial/body-nested-models/) | 嵌套模型、list/set/dict |
| 11 | [11_declare_request_example.py](11_declare_request_example.py) | [Declare Request Example Data](https://fastapi.tiangolo.com/tutorial/schema-extra-example/) | `examples` / `example` 示例数据 |
| 12 | [12_extra_data_types.py](12_extra_data_types.py) | [Extra Data Types](https://fastapi.tiangolo.com/tutorial/extra-data-types/) | UUID、datetime、bytes 等扩展类型 |
| 13 | [13_cookie_params.py](13_cookie_params.py) | [Cookie Parameters](https://fastapi.tiangolo.com/tutorial/cookie-params/) | 读取 Cookie |
| 14 | [14_header_params.py](14_header_params.py) | [Header Parameters](https://fastapi.tiangolo.com/tutorial/header-params/) | 读取 Header、下划线转连字符 |
| 15 | [15_cookie_param_models.py](15_cookie_param_models.py) | [Cookie Parameter Models](https://fastapi.tiangolo.com/tutorial/cookie-param-models/) | 用模型声明多个 Cookie 参数 |
| 16 | [16_header_param_models.py](16_header_param_models.py) | [Header Parameter Models](https://fastapi.tiangolo.com/tutorial/header-param-models/) | 用模型声明多个 Header 参数 |
| 17 | [17_response_model.py](17_response_model.py) | [Response Model - Return Type](https://fastapi.tiangolo.com/tutorial/response-model/) | 返回类型注解过滤输出字段 |
| 18 | [18_extra_models.py](18_extra_models.py) | [Extra Models](https://fastapi.tiangolo.com/tutorial/extra-models/) | 多个模型、继承、Union 返回 |
| 19 | [19_response_status_code.py](19_response_status_code.py) | [Response Status Code](https://fastapi.tiangolo.com/tutorial/response-status-code/) | `status_code`、`fastapi.status` |
| 20 | [20_form_data.py](20_form_data.py) | [Form Data](https://fastapi.tiangolo.com/tutorial/request-forms/) | 表单字段 `Form()` |
| 21 | [21_form_models.py](21_form_models.py) | [Form Models](https://fastapi.tiangolo.com/tutorial/request-form-models/) | 用模型声明多个表单字段 |
| 22 | [22_request_files.py](22_request_files.py) | [Request Files](https://fastapi.tiangolo.com/tutorial/request-files/) | `File()`、bytes 与 UploadFile |
| 23 | [23_request_forms_and_files.py](23_request_forms_and_files.py) | [Request Forms and Files](https://fastapi.tiangolo.com/tutorial/request-forms-and-files/) | 表单+文件混合 |
| 24 | [24_handling_errors.py](24_handling_errors.py) | [Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/) | `HTTPException`、自定义异常处理器 |
| 25 | [25_path_operation_configuration.py](25_path_operation_configuration.py) | [Path Operation Configuration](https://fastapi.tiangolo.com/tutorial/path-operation-configuration/) | `tags`、`summary`、`deprecated` 等 |
| 26 | [26_json_compatible_encoder.py](26_json_compatible_encoder.py) | [JSON Compatible Encoder](https://fastapi.tiangolo.com/tutorial/encoder/) | `jsonable_encoder` |
| 27 | [27_body_updates.py](27_body_updates.py) | [Body - Updates](https://fastapi.tiangolo.com/tutorial/body-updates/) | PUT/PATCH 部分更新、`model_dump` |
| 28 | [28_dependencies.py](28_dependencies.py) | [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) | 依赖注入 `Depends` |
| 29 | [29_classes_as_dependencies.py](29_classes_as_dependencies.py) | [Classes as Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/classes-as-dependencies/) | 类作为依赖 |
| 30 | [30_sub_dependencies.py](30_sub_dependencies.py) | [Sub-dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/sub-dependencies/) | 依赖的依赖（嵌套） |
| 31 | [31_dependencies_in_decorator.py](31_dependencies_in_decorator.py) | [Dependencies in path operation decorators](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-in-path-operation-decorators/) | 装饰器里的依赖 |
| 32 | [32_global_dependencies.py](32_global_dependencies.py) | [Global Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/global-dependencies/) | 全局依赖 |
| 33 | [33_dependencies_with_yield.py](33_dependencies_with_yield.py) | [Dependencies with yield](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/) | `yield` 依赖（资源清理） |
| 34 | [34_security_first_steps.py](34_security_first_steps.py) | [Security - First Steps](https://fastapi.tiangolo.com/tutorial/security/first-steps/) | `OAuth2PasswordBearer` 入门 |
| 35 | [35_security_get_current_user.py](35_security_get_current_user.py) | [Security - Get Current User](https://fastapi.tiangolo.com/tutorial/security/get-current-user/) | 依赖注入获取当前用户 |
| 36 | [36_security_simple_oauth2.py](36_security_simple_oauth2.py) | [Security - Simple OAuth2](https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/) | 用户名/密码登录流程 |
| 37 | [37_security_jwt.py](37_security_jwt.py) | [Security - OAuth2 with JWT](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/) | JWT 令牌、密码哈希 |
| 38 | [38_middleware.py](38_middleware.py) | [Middleware](https://fastapi.tiangolo.com/tutorial/middleware/) | 自定义中间件 |
| 39 | [39_cors.py](39_cors.py) | [CORS](https://fastapi.tiangolo.com/tutorial/cors/) | 跨域资源共享 |
| 40 | [40_sql_databases.py](40_sql_databases.py) | [SQL (Relational) Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/) | SQLModel、SQLite CRUD |
| 41 | [bigger_apps/](bigger_apps/) | [Bigger Applications - Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/) | `APIRouter` 多文件项目结构 |
| 42 | [42_stream_json_lines.py](42_stream_json_lines.py) | [Stream JSON Lines](https://fastapi.tiangolo.com/tutorial/stream-json-lines/) | 逐行流式返回 JSON |
| 43 | [43_server_sent_events.py](43_server_sent_events.py) | [Server-Sent Events](https://fastapi.tiangolo.com/tutorial/server-sent-events/) | SSE 实时推送 |
| 44 | [44_background_tasks.py](44_background_tasks.py) | [Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/) | 后台任务 `BackgroundTasks` |
| 45 | [45_metadata.py](45_metadata.py) | [Metadata and Docs URLs](https://fastapi.tiangolo.com/tutorial/metadata/) | 文档元数据与 URL 配置 |
| 46 | [46_frontend.py](46_frontend.py) | [Frontend](https://fastapi.tiangolo.com/tutorial/frontend/) | `app.frontend()` 托管前端 |
| 47 | [47_static_files.py](47_static_files.py) | [Static Files](https://fastapi.tiangolo.com/tutorial/static-files/) | 静态文件挂载 |
| 48 | [48_testing.py](48_testing.py) | [Testing](https://fastapi.tiangolo.com/tutorial/testing/) | `TestClient` 测试 |
| 49 | [49_debugging.py](49_debugging.py) | [Debugging](https://fastapi.tiangolo.com/tutorial/debugging/) | 调试技巧 |

## 特殊章节的运行方式

- **第 41 章**（多文件项目）是目录而不是单文件：

  ```bash
  uv run fastapi dev tutorial/bigger_apps/main.py
  ```

- **第 48 章**（测试）用 pytest 运行：

  ```bash
  uv run pytest tutorial/48_testing.py -v
  ```

- **第 40 章**（数据库）首次运行会在当前目录生成 `tutorial_database.db` 并自动建表；删除该文件再重启即可重置数据。
- **第 46/47 章**（前端/静态文件）会用到 `tutorial/dist/` 和 `tutorial/static/` 目录，均已就绪。

## 代码质量检查

本项目用 ruff（linter）和 ty（类型检查器）保持整洁：

```bash
uv run ruff check tutorial/
uv run ty check tutorial/
```

## 学习建议

1. 先读文件顶部的注释（每章讲什么）
2. 运行后按"试着访问"清单逐个 URL 测试
3. **故意改错**（比如把 `int` 改成 `str`、删掉默认值），观察 FastAPI 的报错——这是最好的反馈
4. 对照官方文档：<https://fastapi.tiangolo.com/tutorial/>
