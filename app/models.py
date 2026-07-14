from pydantic import BaseModel


class Habit(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
