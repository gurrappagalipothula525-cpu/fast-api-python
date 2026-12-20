from pydantic import BaseModel
from typing import List

class HomeMenuDTO(BaseModel):
    id: int
    name: str
    path: str
    icon: str

class HomeResponseDTO(BaseModel):
    username: str
    welcome_message: str
    menus: List[HomeMenuDTO]