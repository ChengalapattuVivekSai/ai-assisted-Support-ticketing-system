from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.worker.celery_app import celery_app
from app.core.database import SessionLocal
from app.models.ticket import Ticket, TicketStatus
import time


@celery_app.task(bind=True, max_retries=3)
def process_ticket_ai(self, ticket_id: str):
    """
    Production-safe worker task.

    Guarantees:
    - idempotent processing
    - safe retries
    - clean DB lifecycle
    - proper status transitions
    """
    db: Session = SessionLocal()

    try:
        #step 1 fetch ticket
        ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

        if not ticket:
            print(f"[Worker] Ticket {ticket_id} not found")
            return
        
          # 🛑step 2 Idempotency guard
        if ticket.status != TicketStatus.AI_QUEUED:
            print(f"[Worker] Ticket {ticket_id} already handled, skipping")
            return
        
         # 🔵 mark in progress
        ticket.status = TicketStatus.AI_IN_PROGRESS
        db.commit()
        db.refresh(ticket)

        print(f"[Worker] Ticket {ticket_id} → AI_IN_PROGRESS")
        
        #step 4 simualation of ai work
        time.sleep(3)  # simulate AI delay

        # 🟢 STEP 5 — Mark PROCESSED        ticket.status = TicketStatus.AI_PROCESSED
        ticket.status = TicketStatus.AI_PROCESSED
        db.commit()
        db.refresh(ticket)

        print(f"[Worker] Ticket {ticket_id} processed successfully")

    except SQLAlchemyError as db_exc:
        db.rollback()
        print(f"[Worker][DB_ERROR] {db_exc}")
        raise self.retry(exc=db_exc, countdown=5)

    except Exception as exc:
        db.rollback()

         # 🔴 STEP 6 — Mark FAILED safely
        try:
            ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
            if ticket:
                ticket.status = TicketStatus.AI_FAILED
                db.commit()
        except Exception:
            db.rollback()

        print(f"[Worker][ERROR] {exc}")
        
        raise self.retry(exc=exc, countdown=5)

    finally:
        db.close()