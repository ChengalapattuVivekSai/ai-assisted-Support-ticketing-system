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
