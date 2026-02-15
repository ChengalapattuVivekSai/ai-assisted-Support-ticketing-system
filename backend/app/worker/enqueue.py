# app/worker/enqueue.py

"""
Async enqueue boundary.

# IMPORTANT:
# - API layer must NOT know Celery details
# - Service layer calls this
# - Day 5 will implement real Celery call
# """

# def enqueue_ai_processing(ticket_id: str) -> None:
#     """
#     Enqueue AI processing job.

#     Day 4 behavior:
#     - Placeholder only
#     - No real async yet

#     Day 5:
#     - Will push to Celery queue
#     """
#     # TODO: Implement in Day 5
#     print(f"[AsyncStub] Ticket {ticket_id} queued for AI processing")

from app.worker.task import process_ticket_ai


def enqueue_ai_processing(ticket_id: str) -> None:
    process_ticket_ai.delay(ticket_id)

