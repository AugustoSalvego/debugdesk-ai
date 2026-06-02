from sqlalchemy.orm import Session

from app.repositories import comment_repository
from app.schemas.comment import CommentCreate
from app.services.ticket_service import get_ticket


def list_comments_by_ticket(db: Session, ticket_id: int):
    get_ticket(db, ticket_id)

    return comment_repository.get_comments_by_ticket_id(db, ticket_id)


def create_comment(db: Session, ticket_id: int, comment_data: CommentCreate):
    get_ticket(db, ticket_id)

    return comment_repository.create_comment(db, ticket_id, comment_data)
