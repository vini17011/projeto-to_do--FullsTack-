from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Task(BaseModel):
    id: int
    name: str
    done: bool = False

tasks = []

@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return task 

@app.get('/tasks', response_model=List[Task])
def list_tasks():
    return tasks

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Tarefa Removida"}
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")