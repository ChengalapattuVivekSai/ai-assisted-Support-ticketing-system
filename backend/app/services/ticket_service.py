from sqlalchemy.orm import Session
from app.models.ticket import Ticket, TicketStatus
from app.worker.enqueue import enqueue_ai_processing




def create_ticket(db: Session, title: str, description: str) -> Ticket:
    ticket = Ticket(
        title=title,
        description=description,
        status=TicketStatus.NEW
    )

    db.add(ticket)
    db.flush()

    # 🔥 Async boundary begins here
    ticket.status = TicketStatus.AI_QUEUED

    db.commit()
    db.refresh(ticket)

    # 🔥 IMPORTANT: enqueue AFTER commit
    enqueue_ai_processing(str(ticket.id))

    return ticket
