from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.ticket import TicketCreate, TicketResponse
from app.services.ticket_service import create_ticket

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.post("/", response_model=TicketResponse)
def create_ticket_api(
    payload: TicketCreate,
    db: Session = Depends(get_db)
):
    ticket = create_ticket(db, payload.title, payload.description)

    return {
        "id": str(ticket.id),
        "title": ticket.title,
        "description": ticket.description,
        "status": ticket.status.value
    }

@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: str, db: Session = Depends(get_db)):
    from app.models.ticket import Ticket

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        return {"error": "Ticket not found"}

    return {
        "id": str(ticket.id),
        "title": ticket.title,
        "description": ticket.description,
        "status": ticket.status.value
    }


@router.patch("/{ticket_id}/resolve")
def resolve_ticket(ticket_id: str, db: Session = Depends(get_db)):
    from app.models.ticket import Ticket, TicketStatus

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        return {"error": "Ticket not found"}

    if ticket.status != TicketStatus.AI_PROCESSED:
        return {"error": "Ticket not ready for resolution"}

    ticket.status = TicketStatus.RESOLVED
    db.commit()

    return {"status": "resolved"}
