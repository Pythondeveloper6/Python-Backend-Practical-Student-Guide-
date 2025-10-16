from celery import Celery
import time

# create celery app
celery_app = Celery(
    "worker",  # app_name
    broker="redis://localhost:6379/0",  # message broker redis,rabbit
    backend="redis://localhost:6379/0",  # backend to store results
)


# create tasks : python function
@celery_app.task
def add_task(a: int, b: int) -> int:
    time.sleep(5)
    return a + b
