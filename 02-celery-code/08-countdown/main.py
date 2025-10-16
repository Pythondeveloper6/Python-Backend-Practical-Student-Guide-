from fastapi import FastAPI, Query
from tasks import add_task

app = FastAPI()


@app.get("/add")
def add(a: int = Query(...), b: int = Query(...), seconds: int = Query(5)):
    task = add_task.apply_async(args=[a, b], countdown=seconds)
    return {"status": "Task Submitted"}
