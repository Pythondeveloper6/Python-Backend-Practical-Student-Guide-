from fastapi import FastAPI, Query
from tasks import add_task

app = FastAPI()


@app.get("/add")
def add(a: int = Query(...), b: int = Query(...)):
    task = add_task.delay(a, b)
    return {"task_id": task.id, "status": "Task Submitted"}
