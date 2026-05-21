import pymysql as sql
import numpy as np
import os


def db_login():
    """
    连接数据库。
    推荐通过环境变量配置数据库凭据，避免硬编码密码。
    
    环境变量（可选）:
        DB_HOST    — 数据库地址 (默认: 127.0.0.1)
        DB_PORT    — 数据库端口 (默认: 3306)
        DB_USER    — 用户名 (默认: root)
        DB_PASS    — 密码 (默认: 123 — 请务必修改！)
        DB_NAME    — 数据库名 (默认: exam)
    """
    host = os.environ.get("DB_HOST", "127.0.0.1")
    port = int(os.environ.get("DB_PORT", 3306))
    user = os.environ.get("DB_USER", "root")
    pwd = os.environ.get("DB_PASS", "123")
    dbname = os.environ.get("DB_NAME", "exam")

    con = sql.connect(
        host=host,
        port=port,
        user=user,
        password=pwd,
        db=dbname,
        charset='utf8',
        autocommit=True
    )

    cursor = con.cursor()
    return con
