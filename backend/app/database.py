"""数据库配置模块"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite 数据库文件路径
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

# 创建数据库引擎
# connect_args={"check_same_thread": False} 是 SQLite 特有配置
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False}
)

# 创建 SessionLocal 类
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建 Base 类
Base = declarative_base()


# 依赖项：获取数据库会话
def get_db():
    """
    数据库会话依赖项
    使用完毕后自动关闭会话
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


