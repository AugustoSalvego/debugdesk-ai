from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.comment import CommentCreate, CommentRead
from app.services import comment_service

router = APIRouter(
    prefix="/tickets/{ticket_id}/comments",
    tags=["Comments"],
)


@router.get("/", response_model=list[CommentRead])
def list_comments(ticket_id: int, db: Session = Depends(get_db)):
    return comment_service.list_comments_by_ticket(db, ticket_id)


@router.post("/", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
def create_comment(
    ticket_id: int,
    comment_data: CommentCreate,
    db: Session = Depends(get_db),
):
    return comment_service.create_comment(db, ticket_id, comment_data)
