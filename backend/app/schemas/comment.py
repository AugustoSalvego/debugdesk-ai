from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CommentBase(BaseModel):
    author: str = Field(min_length=2, max_length=80)
    content: str = Field(min_length=3)


class CommentCreate(CommentBase):
    pass


class CommentRead(CommentBase):
    id: int
    ticket_id: int
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
