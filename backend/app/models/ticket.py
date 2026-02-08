# Without models:

# You write SQL everywhere

# No type safety

# No guarantees

# No refactoring confidence


# With models:

# One source of truth

# IDE autocomplete

# Static checking

# Runtime validation

# Safer queries
import enum
import uuid
from sqlalchemy import Column, String, Text, Enum, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base

class TicketStatus(enum.Enum):
    NEW = "NEW"
    AI_QUEUED = "AI_QUEUED"
    AI_IN_PROGRESS = "AI_IN_PROGRESS"
    AI_PROCESSED = "AI_PROCESSED"
    AI_FAILED = "AI_FAILED"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(Enum(TicketStatus), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
