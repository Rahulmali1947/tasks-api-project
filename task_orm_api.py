from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, TaskModel

app = FastAPI()

class TaskSchema(BaseModel):
    title: str
    done: bool

class TaskResponse(BaseModel):
    id: int
    title: str
    done: bool

    class Config:
        from_attributes = True

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/orm-tasks", response_model=TaskResponse)
def create_task(task: TaskSchema, db: Session = Depends(get_db)):
    new_task = TaskModel(title=task.title, done=task.done)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

from typing import List

@app.get("/orm-tasks", response_model=List[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(TaskModel).all()
    return tasks

@app.get("/orm-tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task

@app.put("/orm-tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated_task: TaskSchema, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    task.title = updated_task.title
    task.done = updated_task.done
    db.commit()
    db.refresh(task)
    return task

@app.delete("/orm-tasks/{task_id}", response_model=TaskResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    db.delete(task)
    db.commit()
    return task