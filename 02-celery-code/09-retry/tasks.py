from celery import Celery, Task
import time

# create celery app
celery_app = Celery(
    "worker",  # app_name
    broker="redis://localhost:6379/0",  # message broker redis,rabbit
    backend="redis://localhost:6379/0",  # backend to store results
)


class RetryTask(Task):
    autoretry_for = (Exception,)
    retry_kwargs = {"max_retries": 3, "countdown": 2}
    retry_backoff = True


# create tasks : python function
@celery_app.task(base=RetryTask, bind=True)
def add_task(self, a: int, b: int) -> int:
    x = 0.2
    if x < 1:
        raise Exception("value error ...")

    return a + b
