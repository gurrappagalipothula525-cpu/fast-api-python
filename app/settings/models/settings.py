from pydantic import BaseModel
from typing import Optional

class SettingsUpdateDTO(BaseModel):
    theme: Optional[str] = "light"
    language: Optional[str] = "en"
    notifications: Optional[bool] = True
    timezone: Optional[str] = "Asia/Kolkata"

class SettingsResponseDTO(BaseModel):
    user_id: int
    theme: str
    language: str
    notifications: bool
    timezone: str