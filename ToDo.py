from typing import Optional
from pydantic import BaseModel, Field


class ToDoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=1, max_length=200)
    priority: int = Field(gt=0, lt=6)
    complete: bool

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Get groceries",
                "description": "Running out of groceries",
                "priority": 5,
                "complete": False,
            }
        }
    }
