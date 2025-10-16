from fastapi import FastAPI, Query
from tasks import add_task

app = FastAPI()


@app.get("/add")
def add(a: int = Query(...), b: int = Query(...), queue: str = Query("queue1")):
    task = add_task.apply_async(args=[a, b], queue=queue)
    return {"status": "Task Submitted"}
