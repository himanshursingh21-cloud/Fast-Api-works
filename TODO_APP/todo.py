from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Point to the templates folder inside our todo_app folder structure
templates = Jinja2Templates(directory="todo_app/templates")

# In-memory database array matrix
todo_db = [
    {"id": 1, "task": "Complete FastAPI Day 1 Setup", "completed": True},
    {"id": 2, "task": "Master Jinja2 Template Inheritance", "completed": True},
    {"id": 3, "task": "Build Dynamic List Maker App", "completed": False}
]

# READ: Render the complete dashboard view interface
@app.get("/", name="todo_home")
async def get_todos(request: Request):
    return templates.TemplateResponse(request, "todo.html", {"todos": todo_db})

# CREATE: Process Form Data payloads sent by the interface
@app.post("/add")
async def add_todo(task: str = Form(...)):
    new_id = todo_db[-1]["id"] + 1 if todo_db else 1
    new_todo = {
        "id": new_id,
        "task": task,
        "completed": False
    }
    todo_db.append(new_todo)
    return RedirectResponse(url="/", status_code=303)

# UPDATE: Toggle completed state configurations
@app.get("/toggle/{todo_id}")
async def toggle_todo(todo_id: int):
    for todo in todo_db:
        if todo["id"] == todo_id:
            todo["completed"] = not todo["completed"]
            return RedirectResponse(url="/", status_code=303)
    raise HTTPException(status_code=404, detail="Todo not found")

# DELETE: Purge records out of memory
@app.get("/delete/{todo_id}")
async def delete_todo(todo_id: int):
    global todo_db
    todo_db = [todo for todo in todo_db if todo["id"] != todo_id]
    return RedirectResponse(url="/", status_code=303)