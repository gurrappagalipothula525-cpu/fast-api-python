from pydantic import BaseModel
from typing import List

class DashboardCardDTO(BaseModel):
    title: str
    value: int | float | str
    icon: str

class DashboardResponseDTO(BaseModel):
    username: str
    total_users: int
    active_users: int
    inactive_users: int
    cards: List[DashboardCardDTO]