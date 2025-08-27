from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class BookBase(BaseModel):
    """Base schema for Book data"""
    title: str = Field(..., title="Title of the book", min_length=1, max_length=100)
    author: str = Field(..., title="Author of the book", min_length=1, max_length=100)
    description: Optional[str] = Field(None, title="Description of the book")
    price: float = Field(..., title="Price of the book", ge=0)


class BookCreate(BookBase):
    """Schema for creating a new book"""
    pass


class BookUpdate(BaseModel):
    """Schema for updating a book"""
    title: Optional[str] = Field(None, title="Title of the book", min_length=1, max_length=100)
    author: Optional[str] = Field(None, title="Author of the book", min_length=1, max_length=100)
    description: Optional[str] = Field(None, title="Description of the book")
    price: Optional[float] = Field(None, title="Price of the book", ge=0)


class BookResponse(BookBase):
    """Schema for book response data"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: datetime