from fastapi import FastAPI, Query
from tasks import add_task
from celery import chain

app = FastAPI()


@app.get("/sequence-stateless")
def sequence_stateless(count: int = Query(...)):
    tasks = [add_task.si(4, 6) for _ in range(count)]  # ignore previous output(return)
    result = chain(*tasks).apply_async()
    return {"status": f"{count} Tasks was submitted"}


@app.get("/sequence-statefull")
def sequence_statefull(count: int = Query(...)):
    tasks = [add_task.s(1, 1)]
    for i in range(1, count):
        tasks.append(add_task.s(i))  # next task take first task return as param0

    result = chain(*tasks).apply_async()
    return {"status": f"{count} Tasks was submitted"}
