from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.ticket import TicketCreate, TicketRead, TicketUpdate
from app.services import ticket_service

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
)


@router.get("/", response_model=list[TicketRead])
def list_tickets(db: Session = Depends(get_db)):
    return ticket_service.list_tickets(db)


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    return ticket_service.get_ticket(db, ticket_id)


@router.post("/", response_model=TicketRead, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket_data: TicketCreate, db: Session = Depends(get_db)):
    return ticket_service.create_ticket(db, ticket_data)


@router.patch("/{ticket_id}", response_model=TicketRead)
def update_ticket(
    ticket_id: int,
    ticket_data: TicketUpdate,
    db: Session = Depends(get_db),
):
    return ticket_service.update_ticket(db, ticket_id, ticket_data)


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket_service.delete_ticket(db, ticket_id)
