from fastapi import FastAPI , HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks = []
next_id = 1

class Task(BaseModel):
    
    title : str
    done : bool = False
    
    
@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/task")
def add_tasks(task:Task):
    
    global next_id
    
    new_task = {
        "id" : next_id,
        "title" : task.title,
        "done":task.done
    }
    
    tasks.append(new_task)
    next_id += 1
    
    return new_task

@app.get("/task")
def get_task(id:int):
    
    task = next((task for task in tasks if task["id"] == id),None)
    
    if task is None :
        raise HTTPException(
            status_code = 404,
            detail = "Tache introuvable"    
        )
    
    return task

@app.put("/task_change")
def update_task(id:int, updated_task:Task):
    
    task = next((task for task in tasks if task["id"] == id),None)
    
    if task is None :
        raise HTTPException(
            status_code = 404,
            detail = "Tache introuvable"    
        )
    
    task["title"] = updated_task.title
    task["done"] = updated_task.done
    
    return task
        

    
@app.delete("/task_delete")
def delete_task(id:int):
    global tasks
    
    task = next((task for task in tasks if task["id"] == id),None)
    
    if task is None :
        raise HTTPException(
            status_code = 404,
            detail = "Tache introuvable"    
        )
        
    tasks.remove(task)
    
    return ({"message":"Tache supprimée"})
        
    
    





#uvicorn main:app --reload(main :nom du fichier)