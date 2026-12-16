
from sqlalchemy import (
    Column, Integer, String, Text,
    Float, DateTime, ForeignKey, Enum, func
)
from sqlalchemy.orm import relationship
from backend.database import Base
import enum


class AgentStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    agent_type = Column(String(100), nullable=False)

    framework = Column(String(100), nullable=True)

    api_key_hash = Column(
        String(255),
        unique=True,
        nullable=False
    )

    status = Column(
        Enum(AgentStatus),
        default=AgentStatus.INACTIVE,
        nullable=False
    )

    trust_score = Column(Float, default=50.0, nullable=False)

    risk_score = Column(Float, default=0.0, nullable=False)

    owner_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )

    owner = relationship("User", back_populates="agents")
