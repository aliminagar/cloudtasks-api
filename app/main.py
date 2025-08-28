from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .db import get_db, Base, engine
from . import models, schemas

# Create tables (demo convenience)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CloudTasks API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks")
def list_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()

@app.post("/tasks", response_model=schemas.TaskOut)
def create_task(task: schemas.TaskIn, db: Session = Depends(get_db)):
    new = models.Task(title=task.title, done=False)
    db.add(new)
    db.commit()
    db.refresh(new)
    return new
