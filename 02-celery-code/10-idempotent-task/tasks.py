from celery import Celery
import time

# create celery app
celery_app = Celery(
    "worker",  # app_name
    broker="redis://localhost:6379/0",  # message broker redis,rabbit
    backend="redis://localhost:6379/0",  # backend to store results
)


# create tasks : python function
@celery_app.task(bind=True)
def add_task(self, a: int, b: int) -> int:
    key = f"idempotent:{a}:{b}"  # idempotent:10:20

    # try to get result
    result = self.backend.get(key)
    if result:
        return int(result)

    value = a + b
    self.backend.set(key, value)
    return value
