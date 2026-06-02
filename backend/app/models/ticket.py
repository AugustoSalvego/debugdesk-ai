from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)

    status = Column(String(30), nullable=False, default="open")
    priority = Column(String(30), nullable=False, default="medium")
    category = Column(String(50), nullable=False, default="unknown")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    comments = relationship("Comment", back_populates="ticket")
