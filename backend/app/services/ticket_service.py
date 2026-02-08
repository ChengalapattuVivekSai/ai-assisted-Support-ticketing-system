from sqlalchemy.orm import Session
from app.models.ticket import Ticket, TicketStatus


def create_ticket(db: Session, title: str, description: str) -> Ticket:
    ticket = Ticket(
        title=title,
        description=description,
        status=TicketStatus.NEW
    )

    db.add(ticket)
    db.flush()  # ID generated but not committed

    ticket.status = TicketStatus.AI_QUEUED

    db.commit()
    db.refresh(ticket)

    return ticket