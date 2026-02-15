# app/worker/celery_app.py

"""
Celery application placeholder.

Day 4 purpose:
- Define async boundary
- Prepare worker infrastructure

Actual Celery wiring happens in Day 5.
"""


# celery_app = None  # Will be initialized in Day 5

from celery import Celery
import os

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)

celery_app = Celery(
    "asyncassist",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

import app.worker.task  # ← ADD THIS LINE


celery_app.conf.task_routes = {
    "app.worker.task.*": {"queue": "ai_queue"}
}
