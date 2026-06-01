from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories import ticket_repository
from app.schemas.ticket import TicketCreate, TicketUpdate

VALID_STATUSES = {"open", "in_progress", "resolved", "closed"}
VALID_PRIORITIES = {"low", "medium", "high", "critical"}
VALID_CATEGORIES = {"frontend", "backend", "database", "integration", "unknown"}


def _validate_ticket_fields(
    status_value: str | None,
    priority: str | None,
    category: str | None,
):
    if status_value is not None and status_value not in VALID_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid status. Use one of: {sorted(VALID_STATUSES)}",
        )

    if priority is not None and priority not in VALID_PRIORITIES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid priority. Use one of: {sorted(VALID_PRIORITIES)}",
        )

    if category is not None and category not in VALID_CATEGORIES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid category. Use one of: {sorted(VALID_CATEGORIES)}",
        )


def list_tickets(db: Session):
    return ticket_repository.get_all_tickets(db)


def get_ticket(db: Session, ticket_id: int):
    ticket = ticket_repository.get_ticket_by_id(db, ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )

    return ticket


def create_ticket(db: Session, ticket_data: TicketCreate):
    _validate_ticket_fields(
        ticket_data.status,
        ticket_data.priority,
        ticket_data.category,
    )

    return ticket_repository.create_ticket(db, ticket_data)


def update_ticket(db: Session, ticket_id: int, ticket_data: TicketUpdate):
    ticket = get_ticket(db, ticket_id)

    _validate_ticket_fields(
        ticket_data.status,
        ticket_data.priority,
        ticket_data.category,
    )

    return ticket_repository.update_ticket(db, ticket, ticket_data)


def delete_ticket(db: Session, ticket_id: int):
    ticket = get_ticket(db, ticket_id)

    ticket_repository.delete_ticket(db, ticket)
