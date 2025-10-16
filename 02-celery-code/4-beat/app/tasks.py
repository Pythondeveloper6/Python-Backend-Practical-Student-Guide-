from celery import Celery
import time
import celeryconfig
from celery.schedules import crontab

# create celery app
celery_app = Celery("worker")
celery_app.config_from_object(celeryconfig)


# cofigure task to run every 10 seconds
celery_app.conf.beat_schedule = {
    "my_add_task": {"task": "tasks.add_task", "schedule": crontab(hour=15, minute=17)}
}


# create tasks : python function
@celery_app.task
def add_task():
    print("start ...")
    print("end ...")
