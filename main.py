from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class ToDo(BaseModel):
    id: int
    title: str
    is_completed: bool

@app.post("/todos")
def create_todo(todo:ToDo):
    todos.append(todo)
    return {
            "message": "Task added",
            "data": todo
            }    

@app.get("/todos")
def get_todos():
    return todos

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error": "Todo not found"}




