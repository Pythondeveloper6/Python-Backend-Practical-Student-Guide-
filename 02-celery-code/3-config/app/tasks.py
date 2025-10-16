from celery import Celery
import time
import celeryconfig


# create celery app
celery_app = Celery("worker")
celery_app.config_from_object(celeryconfig)


# create tasks : python function
@celery_app.task
def add_task(a: int, b: int) -> int:
    time.sleep(6)
    return a + b
