from pydantic import BaseModel, Field
from typing import Optional

class NoteData(BaseModel):
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)

class NoteUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    content: Optional[str] = Field(default=None, min_length=1)