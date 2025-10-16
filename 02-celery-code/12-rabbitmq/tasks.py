from celery import Celery
import time

# create celery app
celery_app = Celery(
    "worker",  # app_name
    broker="amqp://guest:guest@localhost:5672//",
    backend="rpc://",
)


# create tasks : python function
@celery_app.task
def add_task(a: int, b: int) -> int:
    time.sleep(5)
    return a + b
