from pydantic import BaseModel, Field
from uuid import UUID, uuid4


class ChoiceCreate(BaseModel):
    """Modelo para escribir"""
    description: str = Field(min_length=1, max_length=100)
   
class Choice(ChoiceCreate):
    """Modelo para leer"""
    id: UUID = Field(default_factory=uuid4)
    label: int=Field(gt=0, lt=6)