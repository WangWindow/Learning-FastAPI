"""
第 40 章 · SQL (Relational) Databases（关系型数据库）

官方文档: https://fastapi.tiangolo.com/tutorial/sql-databases/

概念：用 SQLModel 把数据库表映射成 Python 类，把数据库行变成对象。
  * SQLModel（官方推荐，比纯 SQLAlchemy 更简洁）：
      uv add sqlmodel
  * 建表：类继承 SQLModel 且 table=True；每个属性是一个字段
  * 引擎：create_engine("sqlite:///xxx.db") 连接数据库
  * 建表语句：SQLModel.metadata.create_all(engine)
  * 依赖注入 Session：用 yield 依赖，请求结束自动关闭会话

运行：
  uv run fastapi dev tutorial/40_sql_databases.py
  （首次运行会在当前目录生成 tutorial_database.db 并自动建表）

试着访问：
  * POST http://127.0.0.1:8000/heroes/
    发送 {"name": "Deadpond", "secret_name": "Dive Wilson", "age": 30}
  * GET  http://127.0.0.1:8000/heroes/    -> 列出所有英雄
  * GET  http://127.0.0.1:8000/heroes/1   -> 按 id 查询
  * DELETE http://127.0.0.1:8000/heroes/1 -> 删除
  提示：删除后想重置，删掉 tutorial_database.db 再重启即可
"""

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select

# 连接 SQLite 数据库（文件会创建在当前运行目录）
sqlite_file_name = "tutorial_database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# connect_args: SQLite 多线程需要这个参数（FastAPI 官方教程里的写法）
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


# 定义表模型：Hero 表，id 主键，name/secret_name 必填，age 可选
class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None


# 启动时建表（生产环境应该用迁移工具，这里简化演示）
SQLModel.metadata.create_all(engine)


# 依赖：每次请求开一个 Session，用完自动关闭（yield 依赖）
def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]

app = FastAPI()


@app.post("/heroes/")
def create_hero(hero: Hero, session: SessionDep) -> Hero:
    # 把对象加入会话并提交，回填自动生成的 id
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@app.get("/heroes/")
def read_heroes(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Hero]:
    # select() 查询全部，offset/limit 分页
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return list(heroes)


@app.get("/heroes/{hero_id}")
def read_hero(hero_id: int, session: SessionDep) -> Hero:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


@app.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int, session: SessionDep) -> dict:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}
