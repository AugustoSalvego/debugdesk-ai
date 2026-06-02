from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.schemas.comment import CommentCreate


def get_comments_by_ticket_id(db: Session, ticket_id: int):
    return (
        db.query(Comment)
        .filter(Comment.ticket_id == ticket_id)
        .order_by(Comment.created_at.asc())
        .all()
    )


def create_comment(db: Session, ticket_id: int, comment_data: CommentCreate):
    comment = Comment(
        ticket_id=ticket_id,
        **comment_data.model_dump(),
    )

    db.add(comment)
    db.commit()
    db.refresh(comment)

    return comment
