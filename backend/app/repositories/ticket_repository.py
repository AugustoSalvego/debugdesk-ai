from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketUpdate


def get_all_tickets(db: Session):
    return db.query(Ticket).order_by(Ticket.created_at.desc()).all()


def get_ticket_by_id(db: Session, ticket_id: int):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def create_ticket(db: Session, ticket_data: TicketCreate):
    ticket = Ticket(**ticket_data.model_dump())

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


def update_ticket(db: Session, ticket: Ticket, ticket_data: TicketUpdate):
    update_data = ticket_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(ticket, field, value)

    db.commit()
    db.refresh(ticket)

    return ticket


def delete_ticket(db: Session, ticket: Ticket):
    db.delete(ticket)
    db.commit()
