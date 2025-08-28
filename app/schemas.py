from pydantic import BaseModel

class TaskIn(BaseModel):
    title: str

class TaskOut(TaskIn):
    id: int
    done: bool = False
    class Config:
        orm_mode = True
