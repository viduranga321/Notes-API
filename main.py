from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory storage
tasks = []

# Task model
class Task(BaseModel):
    title: str
    completed: bool = False

# Root API
@app.get("/")
def read_root():
    return {"message": "Task API is running"}

# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# Add a new task
@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return {"message": "Task added successfully", "task": task}
