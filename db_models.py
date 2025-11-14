from sqlalchemy import Column, Float, String
from sqlalchemy.orm import declarative_base
from sqlalchemy.dialects.postgresql import UUID

Base = declarative_base()

# SQLAlchemy models. Database level.

class BrandDB(Base):
    __tablename__ = "brands"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    warmth = Column(Float)
    seriousness = Column(Float)
    technicality = Column(Float)
    formality = Column(Float)
    playfulness = Column(Float)
