from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

DATABASE_URL = "sqlite:///./tasks_orm.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    done = Column(Boolean, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("UserModel", back_populates="tasks")

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    tasks = relationship("TaskModel", back_populates="owner")

Base.metadata.create_all(bind=engine)