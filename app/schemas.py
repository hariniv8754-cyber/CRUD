
from pydantic import BaseModel, Field
from typing import Literal


class NoteCreate(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=100
    )

    content: str = Field(
        min_length=1,
        max_length=5000
    )


class NoteUpdate(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=100
    )

    content: str = Field(
        min_length=1,
        max_length=5000
    )


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str


class MessageCreate(BaseModel):
    role: Literal["user", "assistant"]

    content: str = Field(
        min_length=1,
        max_length=2000
    )


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
