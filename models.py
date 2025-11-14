import uuid

from pydantic import BaseModel, Field


# Pydantic models. Application level.

class Brand(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    name: str

    # Attributes of brand. Move out into a normalized model when expanding the app.
    warmth: float
    seriousness: float
    technicality: float
    formality: float
    playfulness: float

    class Config:
        orm_mode = True
