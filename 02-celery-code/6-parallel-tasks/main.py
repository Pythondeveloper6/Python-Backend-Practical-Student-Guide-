from fastapi import FastAPI, Query
from tasks import add_task

app = FastAPI()


@app.get("/parallel")
def parallel(count: int = Query(...)):
    tasks_ids = []
    for _ in range(count):
        task = add_task.delay(5, 6)
        tasks_ids.append(task.id)

    return {"tasks": tasks_ids}
